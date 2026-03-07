import sys
import os
import argparse
from dotenv import load_dotenv

# Add the parent directory to the path so we can import pipeline
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pipeline import process_audio

def main():
    # Load environment variables
    load_dotenv()
    
    # Check if AssemblyAI API key is set
    if not os.getenv("ASSEMBLYAI_API_KEY"):
        print("Error: ASSEMBLYAI_API_KEY is not set in your .env file.")
        print("Please add it before running the test.")
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Test AssemblyAI transcription with Poli Júnior configuration.")
    parser.add_argument("file_path", help="Path to the audio or video file (e.g., test.mp3)")
    args = parser.parse_args()

    file_path = args.file_path

    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        sys.exit(1)

    print("-" * 50)
    print(f"Testing advanced transcription on: {file_path}")
    print("Features enabled: Diarization (Speaker identification), Specialized Prompt Data, Target Word Boosting.")
    print("-" * 50)

    try:
        # Call the actual pipeline function
        context = {
            "org_name": "Tech Corp",
            "org_setor": "Information Technology",
            "person_name": "John Doe",
            "owner_name": "Sales Rep A",
            "person_position": "CTO"
        }
        result_text = process_audio(file_path, context=context)
        
        print("\n=== TRANSCRIPTION RESULT ===\n")
        print(result_text)
        print("\n============================\n")
        print("Test completed successfully.")
        
    except Exception as e:
        print(f"\nFailed to process audio: {e}")

if __name__ == "__main__":
    main()
