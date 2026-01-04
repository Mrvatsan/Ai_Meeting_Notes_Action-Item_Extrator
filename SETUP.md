# Setup Instructions

## 1. Clone the repository
```bash
git clone https://github.com/Mrvatsan/Ai_Meeting_Notes_Action-Item_Extrator.git
cd Ai_Meeting_Notes_Action-Item_Extrator
```

## 2. Create a virtual environment
```bash
python -m venv .venv
```

## 3. Activate the virtual environment
**Windows:**
```bash
.venv\Scripts\activate
```

**Mac/Linux:**
```bash
source .venv/bin/activate
```

## 4. Install dependencies
```bash
pip install -r requirements.txt
```

## 5. Set up your API key
Create a `.env` file in the project root and add your Groq API key:
```
GROQ_API_KEY=your_api_key_here
```

Get your free API key from: https://console.groq.com/keys

## 6. Run the application

**Streamlit Web Interface:**
```bash
streamlit run app.py
```

**Command Line:**
```bash
python meeting_analyzer.py example_meeting.txt
```

Your Streamlit app will open at: http://localhost:8501
