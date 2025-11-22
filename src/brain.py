import ollama
import json

# We define the "System Prompt" as a constant
SYSTEM_PROMPT = """
You are a Meeting Analyst. 
Output a valid JSON object with exactly these keys:
1. "summary": (string) One sentence summary.
2. "action_items": (list of objects) [{"owner": "Name", "task": "Task"}].
3. "sentiment": (string) Positive, Neutral, or Negative.

Do not output markdown formatting or explanations. Just the raw JSON.
"""

def analyze_transcript(transcript_text):
    """
    Takes text, sends it to Llama 3.2, and returns a Python Dictionary.
    """
    print("🧠 The Brain is analyzing (forcing JSON output)...")
    
    try:
        response = ollama.chat(
            model='llama3.2:3b', # Using the specific tag for stability
            messages=[
                {'role': 'system', 'content': SYSTEM_PROMPT},
                {'role': 'user', 'content': transcript_text}
            ],
            format='json' # This forces Llama to output strict JSON
        )
        
        raw_content = response['message']['content']
        
        # Parse the string into a Python Dictionary
        return json.loads(raw_content)
        
    except Exception as e:
        print(f"❌ Brain Error: {e}")
        # Return a "Safety" dictionary so the system doesn't crash
        return {
            "summary": "Error analyzing meeting.",
            "action_items": [],
            "sentiment": "Neutral"
        }

if __name__ == "__main__":
    # Test the JSON output
    test_text = "Alex needs to fix the server by 5 PM."
    print(analyze_transcript(test_text))