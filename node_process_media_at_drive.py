import os
import re
import tempfile
from typing import List, Dict
from pipeline import process_audio, process_pdf, cleanup_local_file
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
import io

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
CREDENTIALS_FILE = os.path.join(os.path.dirname(__file__), 'credentials.json')
TOKEN_FILE = os.path.join(os.path.dirname(__file__), 'token.json')

def get_drive_service():
    """Initializes and returns the Google Drive API service using OAuth2 User Credentials."""
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_FILE):
                raise FileNotFoundError(f"OAuth credentials not found at {CREDENTIALS_FILE}. Please download OAuth Client ID credentials from GCP.")
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())

    service = build('drive', 'v3', credentials=creds)
    return service

def extract_folder_id(drive_link: str) -> str:
    """Extracts the Google Drive folder/file ID from the URL."""
    # Matches IDs in URLs like:
    # https://drive.google.com/drive/folders/1ABC1234
    # https://drive.google.com/file/d/1ABC1234/view
    # id=1ABC1234
    match = re.search(r"[-\w]{25,}", drive_link)
    if match:
        return match.group(0)
    raise ValueError(f"Could not extract a valid Google Drive ID from the link: {drive_link}")

def download_file_from_drive(service, file_id: str, file_name: str, download_dir: str) -> str:
    """Downloads a single file from Google Drive."""
    request = service.files().get_media(fileId=file_id)
    file_path = os.path.join(download_dir, file_name)
    
    with open(file_path, 'wb') as f:
        downloader = MediaIoBaseDownload(f, request)
        done = False
        while not done:
            status, done = downloader.next_chunk()
    return file_path

def download_from_drive(drive_link: str) -> List[str]:
    """
    Given a Google Drive link, downloads all files inside the folder (or the specific file)
    returns a list of local file paths.
    """
    service = get_drive_service()
    folder_or_file_id = extract_folder_id(drive_link)
    
    downloaded_files = []
    download_dir = tempfile.mkdtemp(prefix="drive_downloads_")
    
    # First, let's check if the ID is a folder or a single file
    try:
        file_meta = service.files().get(fileId=folder_or_file_id, fields="id, name, mimeType", supportsAllDrives=True).execute()
        
        if file_meta['mimeType'] == 'application/vnd.google-apps.folder':
            # It's a folder, list all files inside
            query = f"'{folder_or_file_id}' in parents and trashed = false"
            results = service.files().list(q=query, fields="files(id, name)", supportsAllDrives=True, includeItemsFromAllDrives=True, corpora="allDrives").execute()
            items = results.get('files', [])
            
            for item in items:
                print(f"Downloading {item['name']}...")
                local_path = download_file_from_drive(service, item['id'], item['name'], download_dir)
                downloaded_files.append(local_path)
        else:
            # It's a single file
            print(f"Downloading {file_meta['name']}...")
            local_path = download_file_from_drive(service, file_meta['id'], file_meta['name'], download_dir)
            downloaded_files.append(local_path)
            
    except Exception as e:
        print(f"Error accessing Google Drive API: {e}")
        # Could be permissions issue or wrong ID
        raise
        
    return downloaded_files

def process_media_at_drive(state: dict) -> dict:
    """
    Process all media inside the drive link (video, text, pdf)
    using Google Drive Service Account, AssemblyAI, and Docling.
    """
    drive_link = state.get("drive_link")
    print(f"-> [process_media_at_drive] Querying private drive link {drive_link}...")
    
    if state.get("is_manual_transcription", False):
        print("-> [process_media_at_drive] Skipping extraction (Manual transcription text directly provided).")
        return {"drive_transcriptions": []}
    
    if not drive_link or str(drive_link).lower() == "n/a":
        return {"drive_transcriptions": ["Nenhum link do Drive foi fornecido na inserção."]}
        
        
    extracted_transcriptions = []
    
    try:
        # 1. Download files locally
        local_files = download_from_drive(drive_link)
        
        # 2. Iterate and extract
        audio_extensions = ['.mp3', '.m4a', '.wav', '.ogg', '.flac', '.mp4', '.mkv', '.avi', '.mov']
        pdf_extensions = ['.pdf']
        text_extensions = ['.txt', '.md', '.csv']
        
        for file_path in local_files:
            filename = os.path.basename(file_path)
            ext = os.path.splitext(filename)[1].lower()
            
            try:
                if ext in audio_extensions:
                    print(f"Sending {filename} to AssemblyAI...")
                    # Pass the state forward as context
                    text = process_audio(file_path, context=state)
                    extracted_transcriptions.append(f"[Áudio/Vídeo - {filename}]:\n{text}")
                    
                elif ext in pdf_extensions:
                    print(f"Sending {filename} to Docling...")
                    text = process_pdf(file_path)
                    extracted_transcriptions.append(f"[PDF - {filename}]:\n{text}")
                    
                elif ext in text_extensions:
                    print(f"Reading text file {filename}...")
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        text = f.read()
                    extracted_transcriptions.append(f"[Texto - {filename}]:\n{text}")
                    
                else:
                    print(f"Skipping {filename}: unsupported format.")
                    
            except Exception as e:
                print(f"Error processing {filename}: {e}")
                extracted_transcriptions.append(f"[Erro ao processar {filename}]: {e}")
            finally:
                # 3. Clean up
                cleanup_local_file(file_path)
                
    except Exception as e:
        error_msg = f"Failed to access or process Drive link: {str(e)}"
        print(error_msg)
        extracted_transcriptions.append(error_msg)
        
    return {"drive_transcriptions": extracted_transcriptions}
