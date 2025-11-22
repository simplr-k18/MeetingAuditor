import sys
import os
from transcribe import listen_and_transcribe
from brain import analyze_transcript
from memory import MemorySystem

def run_auditor(audio_path):
    print("\n" + "="*50)
    print(f"🚀 STARTING MEETING AUDITOR: {audio_path}")
    print("="*50)

    # 1. INITIALIZE MEMORY
    try:
        mem = MemorySystem()
    except Exception as e:
        print(f"❌ Database Error: {e}")
        return

    # 2. THE EAR (Transcribe)
    try:
        transcript = listen_and_transcribe(audio_path)
        print("\n📝 Raw Transcript generated.")
    except Exception as e:
        print(f"❌ Transcription Failed: {e}")
        return

    # 3. THE BRAIN (Analyze)
    analysis = analyze_transcript(transcript)
    print("\n🧠 Analysis complete.")

    # 4. THE MEMORY (Save)
    try:
        meeting_id = mem.save_meeting(transcript, analysis)
        print(f"\n💾 SAVED TO MEMORY. ID: {meeting_id}")
    except Exception as e:
        print(f"❌ Save Failed: {e}")

    # 5. REPORT
    print("\n" + "-"*30)
    print("📊 FINAL REPORT")
    print("-"*30)
    print(f"Summary:   {analysis.get('summary')}")
    print(f"Sentiment: {analysis.get('sentiment')}")
    print("Action Items:")
    for item in analysis.get('action_items', []):
        print(f"  - [ ] {item['owner']}: {item['task']}")
    print("-"*30)

if __name__ == "__main__":
    # This allows us to run: python src/main.py data/sample.mp3
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = "data/sample.mp3"
    
    if os.path.exists(file_path):
        run_auditor(file_path)
    else:
        print(f"❌ File not found: {file_path}")