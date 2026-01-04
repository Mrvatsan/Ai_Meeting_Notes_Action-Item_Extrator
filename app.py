"""
AI Meeting Intelligence Assistant - Streamlit Web Interface
"""

import streamlit as st
from groq import Groq
import io
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    st.error("⚠️ GROQ_API_KEY not found. Please set it in .env file")
    st.stop()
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
    """Analyze meeting transcript and generate structured notes."""
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Analyze this meeting transcript:\n\n{meeting_text}"}
            ],
            model=model,
            temperature=0.3,
            max_tokens=2048
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error analyzing meeting: {str(e)}"

# Page configuration
st.set_page_config(
    page_title="AI Meeting Intelligence Assistant",
    page_icon="📝",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-size: 1.1rem;
        padding: 0.75rem;
        border-radius: 8px;
    }
    .analysis-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">📝 AI Meeting Intelligence Assistant</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Transform meeting transcripts into structured notes with action items</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("ℹ️ About")
    st.info("""
    This tool analyzes meeting transcripts and automatically extracts:
    - **Action Items** with owners and deadlines
    - **Key Decisions** made
    - **Discussion Points**
    - **Risks & Blockers**
    - **Open Questions**
    """)
    
    st.header("⚙️ Settings")
    model_choice = st.selectbox(
        "AI Model",
        ["llama-3.3-70b-versatile", "llama-3.1-70b-versatile", "mixtral-8x7b-32768"],
        index=0
    )
    
    st.header("📖 Tips")
    st.markdown("""
    - Include speaker names
    - Capture complete conversations
    - Mention dates and deadlines
    - Include blockers discussed
    """)

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📄 Input")
    
    # Option to choose input method
    input_method = st.radio("Choose input method:", ["Upload File", "Paste Text"], horizontal=True)
    
    meeting_text = ""
    
    if input_method == "Upload File":
        uploaded_file = st.file_uploader(
            "Upload meeting transcript (.txt, .md)", 
            type=['txt', 'md'],
            help="Upload a text file containing your meeting transcript"
        )
        if uploaded_file is not None:
            meeting_text = uploaded_file.read().decode('utf-8')
            st.text_area("Preview:", meeting_text, height=300, disabled=True)
    else:
        meeting_text = st.text_area(
            "Paste your meeting transcript here:",
            height=300,
            placeholder="Enter or paste your meeting transcript..."
        )
    
    # Analyze button
    analyze_button = st.button("🔍 Analyze Meeting", type="primary")

with col2:
    st.subheader("📊 Analysis Results")
    
    if analyze_button:
        if not meeting_text or meeting_text.strip() == "":
            st.error("⚠️ Please provide a meeting transcript first!")
        else:
            with st.spinner("🤖 Analyzing meeting transcript..."):
                analysis = analyze_meeting(meeting_text, model=model_choice)
                
                # Store in session state
                st.session_state['analysis'] = analysis
                st.session_state['meeting_text'] = meeting_text
    
    # Display results if available
    if 'analysis' in st.session_state:
        st.markdown('<div class="analysis-box">', unsafe_allow_html=True)
        st.markdown(st.session_state['analysis'])
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Download button
        st.download_button(
            label="📥 Download Analysis",
            data=st.session_state['analysis'],
            file_name="meeting_analysis.md",
            mime="text/markdown",
            use_container_width=True
        )
    else:
        st.info("👆 Upload or paste a meeting transcript and click 'Analyze Meeting' to get started!")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #666;'>Powered by Groq AI • Built with Streamlit</p>",
    unsafe_allow_html=True
)
