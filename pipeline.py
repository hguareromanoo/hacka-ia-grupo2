import os
import atexit
from minio import Minio
import assemblyai as aai
from docling.document_converter import DocumentConverter

# Ensure these are set in .env or system environment manually/via dotenv.
MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "admin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "password123")
MINIO_SECURE = os.getenv("MINIO_SECURE", "False").lower() in ('true', '1', 't')
ASSEMBLYAI_API_KEY = os.getenv("ASSEMBLYAI_API_KEY", "")

# Initialize MinIO Client
minio_client = Minio(
    MINIO_ENDPOINT,
    access_key=MINIO_ACCESS_KEY,
    secret_key=MINIO_SECRET_KEY,
    secure=MINIO_SECURE
)
BUCKET_NAME = "temp-uploads"

# Check if bucket exists locally just in case
if not minio_client.bucket_exists(BUCKET_NAME):
    minio_client.make_bucket(BUCKET_NAME)

# Basic Cleanup Logic (Optional but good for temp-files)
def cleanup_local_file(filepath):
    """Safely removes the local file after processing."""
    try:
        if filepath and os.path.exists(filepath):
            os.remove(filepath)
    except Exception as e:
        print(f"Error removing {filepath}: {e}")

def upload_to_minio(file_path: str, object_name: str) -> str:
    """
    Uploads a file to MinIO and returns the presigned URL for processing (like AssemblyAI).
    Note: AssemblyAI needs a publicly accessible URL or a local file path. Since Minio might be local,
    we'll upload it just to have it in the storage, but we might pass the local path to AssemblyAI if local URL doesn't resolve.
    """
    try:
        minio_client.fput_object(
            BUCKET_NAME,
            object_name,
            file_path,
        )
        print(f"File {object_name} uploaded successfully to MinIO.")
        
        # We can return the URL if the bucket is public, or a presigned URL
        # For public buckets (like our temp-uploads setup via mc policy):
        url = f"http://{MINIO_ENDPOINT}/{BUCKET_NAME}/{object_name}"
        return url
    except Exception as err:
        print(f"Failed to upload {object_name} to Minio: {err}")
        return None


def process_audio(file_path: str, context: dict = None) -> str:
    """Processes audio using AssemblyAI with dynamic context."""
    if not ASSEMBLYAI_API_KEY:
        raise ValueError("ASSEMBLYAI_API_KEY is not set.")
    
    aai.settings.api_key = ASSEMBLYAI_API_KEY
    
    context = context or {}
    org_name = context.get('org_name', '[INDEFINIDO]')
    person_name = context.get('person_name', '[INDEFINIDO]')
    person_position = context.get('person_position', '[INDEFINIDO]')
    org_setor = context.get('org_setor', '[INDEFINIDO]')
    
    prompt = (
        f"Esta é uma reunião de vendas e consultoria da Poli Júnior com {person_name}, que atua como {person_position} na empresa {org_name}, uma empresa do setor de {org_setor}. "
        "A missão da Poli Júnior no Núcleo de Análise e Inteligência de Dados é 'Transformar dados em ativos estratégicos'. "
        "Os tópicos abordados incluem Engenharia de Dados (ETL, ELT, datalakes, cloud, RPA, automação com Python e Power Automate), "
        "Inteligência de Negócios ou BI (dashboards em Power BI, Tableau, Looker Studio, Streamlit), "
        "Ciência de Dados (análise descritiva, diagnóstica, preditiva, machine learning, redes neurais, séries temporais) "
        "e Inteligência Artificial (Copiloto, IA Generativa, Gemini, ChatGPT, visão computacional)."
    )

    word_boost = [
        "Poli Júnior", "Engenharia de Dados", "Ciência de Dados", "BI", "Inteligência de Negócios",
        "RPA", "Power BI", "Tableau", "Looker Studio", "Streamlit", "Power Automate", "Hypera Pharma", "Dengo",
        "Colgate Palmolive", "Tembici", "V.tal", "Copiloto", "Gemini", "ChatGPT", "ETL", "ELT", "Datalake"
    ]
    
    config = aai.TranscriptionConfig(
        speech_models=["universal-3-pro", "universal-2"], 
        language_detection=True,
        speaker_labels=True,
        prompt=prompt,
        word_boost=word_boost
    )
    transcriber = aai.Transcriber(config=config)
    
    print(f"Starting AssemblyAI transcription for: {file_path}...")
    transcript = transcriber.transcribe(file_path)

    if transcript.status == aai.TranscriptStatus.error:
         raise RuntimeError(f"Transcription failed: {transcript.error}")

    if transcript.utterances:
        lines = []
        for utterance in transcript.utterances:
            lines.append(f"Speaker {utterance.speaker}: {utterance.text}")
        return "\n".join(lines)
    else:
        return transcript.text

def process_pdf(file_path: str) -> str:
    """Processes PDF using Docling."""
    print(f"Starting Docling extraction for: {file_path}...")
    converter = DocumentConverter()
    result = converter.convert(file_path)
    document = result.document
    markdown_output = document.export_to_markdown()
    return markdown_output

def process_upload(uploaded_files, processed_cache=None) -> str:
    """
    Main router function. takes a list of streamlit UploadedFiles.
    1. Saves locally temporarily.
    2. Uploads to MinIO.
    3. Branches to AssemblyAI or Docling depending on file type.
    4. Returns extracted text/markdown formatted with XML tags.
    """
    if not uploaded_files:
        return ""
    
    if not isinstance(uploaded_files, list):
        uploaded_files = [uploaded_files]
        
    if processed_cache is None:
        processed_cache = {}
        
    combined_texts = []
    
    for i, uploaded_file in enumerate(uploaded_files, start=1):
        filename = uploaded_file.name
        
        # Check cache
        if filename in processed_cache:
            extracted_text = processed_cache[filename]
        else:
            # 1. Save locally
            temp_local_path = f"./{filename}"
            with open(temp_local_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
                
            extracted_text = ""
            try:
                # 2. Upload to Minio (for storage/tracking)
                minio_url = upload_to_minio(temp_local_path, filename)
                
                # 3. Route based on extension / mime type
                ext = os.path.splitext(filename)[1].lower()
                audio_extensions = ['.mp3', '.m4a', '.wav', '.ogg', '.flac', '.mp4', '.mkv', '.avi', '.mov']
                pdf_extensions = ['.pdf']
                
                if ext in audio_extensions:
                    extracted_text = process_audio(temp_local_path)
                elif ext in pdf_extensions:
                    extracted_text = process_pdf(temp_local_path)
                else:
                    extracted_text = f"Unsupported file type: {ext}. Upload PDF or Audio."
            except Exception as e:
                extracted_text = f"Error processing file: {e}"
            finally:
                # 4. Cleanup local file to prevent clutter
                cleanup_local_file(temp_local_path)
            
            # Save to cache
            processed_cache[filename] = extracted_text

        # 5. Format to XML tags
        ext_clean = os.path.splitext(filename)[1].lower().replace('.', '')
        tipo = ext_clean.upper() if ext_clean else "ARQUIVO"
        
        formatted_entry = f"<input{i}>\n# {tipo}\n{extracted_text}\n</input{i}>"
        combined_texts.append(formatted_entry)
        
    return "\n".join(combined_texts)

