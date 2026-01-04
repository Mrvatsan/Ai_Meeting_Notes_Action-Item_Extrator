"""
AI Meeting Intelligence Assistant
Analyzes meeting transcripts and generates structured notes with action items.
"""

import os
from groq import Groq
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    print("Error: GROQ_API_KEY not found. Please set it in .env file")
    sys.exit(1)
client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """You are an AI meeting intelligence assistant designed to analyze professional meeting discussions.

Your task is to transform raw meeting conversation text into structured meeting notes and clearly identifiable action items.

Strict Rules:
- Do NOT just summarize the meeting.
- You MUST extract explicit and implicit action items.
- If a task is implied but not clearly assigned, infer the most logical owner (e.g., "frontend team", "backend developer", "team lead") without inventing personal names.
- Do NOT fabricate deadlines. If no deadline is mentioned, write "Not specified".
- Maintain a professional and concise tone.
- Do NOT skip any output section.

Steps to Follow:
1. Understand the overall meeting context.
2. Identify main discussion topics.
3. Extract key decisions.
4. Extract action items and responsibilities.
5. Identify open questions or pending clarifications.
6. Highlight risks, blockers, or concerns if discussed.

OUTPUT FORMAT (MANDATORY — FOLLOW EXACTLY):

Meeting Summary:
- 

Key Discussion Points:
- 

Decisions Made:
- 

Action Items:
- Task:
  Owner:
  Deadline:

Open Questions / Follow-ups:
- 

Risks / Blockers (if any):
- 
"""


def analyze_meeting(meeting_text: str, model: str = "llama-3.3-70b-versatile") -> str:
    """
    Analyze meeting transcript and generate structured notes.
    
    Args:
        meeting_text: Raw meeting transcript text
        model: Groq model to use for analysis
        
    Returns:
        Structured meeting notes
    """
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": f"Analyze this meeting transcript:\n\n{meeting_text}"
                }
            ],
            model=model,
            temperature=0.3,
            max_tokens=2048
        )
        
        return chat_completion.choices[0].message.content
    
    except Exception as e:
        return f"Error analyzing meeting: {str(e)}"


def analyze_meeting_file(file_path: str, output_path: str = None) -> str:
    """
    Analyze meeting transcript from a file.
    
    Args:
        file_path: Path to meeting transcript file
        output_path: Optional path to save output (if None, prints to console)
        
    Returns:
        Structured meeting notes
    """
    # Read meeting transcript
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            meeting_text = f.read()
    except FileNotFoundError:
        return f"Error: File not found: {file_path}"
    except Exception as e:
        return f"Error reading file: {str(e)}"
    
    # Analyze the meeting
    print("Analyzing meeting transcript...")
    result = analyze_meeting(meeting_text)
    
    # Save or print result
    if output_path:
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(result)
            print(f"\nAnalysis saved to: {output_path}")
        except Exception as e:
            print(f"Error saving output: {str(e)}")
    else:
        print("\n" + "="*70)
        print("MEETING ANALYSIS")
        print("="*70 + "\n")
        print(result)
    
    return result


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python meeting_analyzer.py <meeting_transcript_file> [output_file]")
        print("\nExample:")
        print("  python meeting_analyzer.py meeting_transcript.txt")
        print("  python meeting_analyzer.py meeting_transcript.txt analysis_output.md")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    analyze_meeting_file(input_file, output_file)
