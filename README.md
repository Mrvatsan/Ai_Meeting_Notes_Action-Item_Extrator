# AI Meeting Intelligence Assistant

An intelligent meeting analysis tool that transforms raw meeting transcripts into structured notes with automatically extracted action items, decisions, and insights.

## Features

✅ Automatically extracts action items (explicit and implicit)  
✅ Identifies task owners and deadlines  
✅ Captures key decisions made during meetings  
✅ Highlights risks, blockers, and open questions  
✅ Powered by Groq's fast LLM API  
✅ Professional, structured output format  

## Prerequisites

- Python 3.7 or higher
- Groq API key (get one free at https://console.groq.com/keys)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Mrvatsan/Ai_Meeting_Notes_Action-Item_Extrator.git
cd Ai_Meeting_Notes_Action-Item_Extrator
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Mac/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Groq API key:
```
GROQ_API_KEY=your_api_key_here
```

## Usage

### 🌐 Streamlit Web Interface (Recommended)

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

Features:
- Upload meeting transcript files or paste text
- Real-time analysis with visual interface
- Download results as markdown
- Choose different AI models

### 💻 Command Line Interface

**Basic Usage (Output to Console):**

```bash
python meeting_analyzer.py <meeting_transcript_file>
```

**Example:**
```bash
python meeting_analyzer.py example_meeting.txt
```

### Save Output to File

```bash
python meeting_analyzer.py <meeting_transcript_file> <output_file>
```

**Example:**
```bash
python meeting_analyzer.py example_meeting.txt meeting_notes.md
```

## Input Format

The meeting transcript should be a plain text file containing the conversation. Format can be:
- Raw conversation text
- Timestamped dialogue
- Speaker-labeled format (e.g., "John: ...")

See [example_meeting.txt](example_meeting.txt) for a sample transcript.

## Output Format

The tool generates structured notes with the following sections:

```
Meeting Summary:
- High-level overview of the meeting

Key Discussion Points:
- Main topics discussed

Decisions Made:
- Important decisions reached

Action Items:
- Task: [Description]
  Owner: [Person/Team]
  Deadline: [Date or "Not specified"]

Open Questions / Follow-ups:
- Unresolved questions

Risks / Blockers (if any):
- Identified risks and obstacles
```

## How It Works

1. **Reads** your meeting transcript file
2. **Analyzes** the content using Groq's LLM (Llama 3.3 70B)
3. **Extracts** action items, decisions, and insights
4. **Generates** professional structured notes
5. **Outputs** to console or saves to file

## Intelligence Features

- **Smart Owner Inference**: If a task isn't explicitly assigned, the AI infers the most logical owner based on context
- **Implicit Action Extraction**: Captures tasks even when not explicitly stated as action items
- **Deadline Detection**: Identifies mentioned deadlines without fabricating dates
- **Risk Identification**: Highlights concerns and blockers discussed
- **Question Tracking**: Lists unresolved questions for follow-up

## Tips for Best Results

- Use clear speaker labels in your transcripts
- Include complete conversations (not heavily edited summaries)
- Mention team members' roles when possible
- Include any dates or deadlines discussed
- Capture blockers and concerns mentioned

## Example Workflow

1. Record your meeting (or have a transcript)
2. Save the transcript as a `.txt` file
3. Run the analyzer:
   ```bash
   python meeting_analyzer.py my_meeting.txt output_notes.md
   ```
4. Review and share the generated notes

## Customization

To modify the analysis behavior, edit the `SYSTEM_PROMPT` in [meeting_analyzer.py](meeting_analyzer.py).

To use a different Groq model, modify the `model` parameter in the `analyze_meeting()` function (default: `llama-3.3-70b-versatile`).

## Security Note

The API key is stored in a `.env` file (not tracked in git). Never commit your API key to version control.

For production use, consider using a secrets management system.

## License

Free to use and modify for your meeting intelligence needs.
