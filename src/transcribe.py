import whisper
import warnings

# Filter out some annoying warnings about "FP16" since we are on a CPU
warnings.filterwarnings("ignore")

def listen_and_transcribe(audio_path):
    """
    The 'Ear' function.
    1. Loads the acoustic model (The Brain).
    2. Processes the audio file (The Ear Canal).
    3. Decodes the sound into text (Cognition).
    """
    
    print(f"🎧 Loading the 'base' model (optimized for CPU)...")
    # We use "base" because it's fast. 
    # "tiny" is faster but dumber. "large" is smarter but needs a GPU.
    model = whisper.load_model("base") 

    print(f"🌊 converting audio waveform to log-mel spectrogram...")
    # ARCHITECTURE NOTE: 
    # The model doesn't "hear" sound. It "sees" a picture of the sound (Spectrogram).
    # It then predicts the next text token based on that image.
    
    print(f"🧠 Transcribing '{audio_path}'...")
    result = model.transcribe(audio_path, fp16=False) # fp16=False is crucial for CPU
    
    return result["text"]

if __name__ == "__main__":
    # This block only runs if you execute this file directly
    audio_file = "data/sample.mp3"
    
    try:
        transcript = listen_and_transcribe(audio_file)
        print("\n" + "="*40)
        print("📝 TRANSCRIPT OUTPUT:")
        print("="*40)
        print(transcript.strip())
        print("="*40)
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Did you install FFmpeg and restart the terminal?")