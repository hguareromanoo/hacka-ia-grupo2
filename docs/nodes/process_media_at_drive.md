# Pipeline Node: `process_media_at_drive`

## Objective
Automatically download and extract information from all media files (video, audio, text, pdf) present in the CRM's attached Google Drive link.

## Inputs (from State)
- `drive_link` (str)
- `org_name`, `org_setor`, `owner_name`, `person_position` (metadata for contextual logs if needed)

## Expected Output
- `drive_transcriptions` (List[str]): Extracted texts, transcriptions, and document contents.

## Suggested Technology Stack
- **Google Drive Access**: `google-api-python-client` or simple regex/requests if files are public.
- **Audio/Video Extraction**: `assemblyai` (Using models `universal-3-pro` or `universal-2`).
- **PDF Extraction**: `docling`.
- **Logic**: No major need for an LLM *agent* here; this is purely an ETL/Extraction script.

## Development Instructions
1. **Google Drive Parsing**:
   Write a utility that takes the `drive_link` and using the Google Drive API, enumerates the file IDs inside that folder.
2. **File Downloading**:
   Temporarily download each file to the local disk.
3. **Extraction Routing**:
   Use a router similar to `pipeline.py`:
   - If `.mp3`, `.mp4`, `.wav` -> Send to AssemblyAI.
   - If `.pdf` -> Send to Docling `DocumentConverter().convert()`.
   - If plain text -> Read directly.
4. **Cleanup**:
   Append the extracted texts to a list and delete the temporary files to keep the container clean.

## Mock implementation pseudo-code:
```python
def process_media_at_drive(state: PipelineState):
    drive_link = state["drive_link"]
    # 1. Expand link, get files.
    # 2. Iterate and download.
    # 3. Transcribe audio/pdfs.
    extracted = ["[Transcribed Audio]: The client says...", "[PDF Content]: Requirements are..."]
    return {"drive_transcriptions": extracted}
```
