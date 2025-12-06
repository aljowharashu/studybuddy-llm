import os
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# =========================
# 1) Load API key & init client
# =========================

# Load environment variables from the .env file (where we stored OPENAI_API_KEY)
load_dotenv()

# Read the API key from the environment
api_key = os.getenv("OPENAI_API_KEY")

# If the key is missing, stop the app with a clear error
if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Add it to your .env file.")

# Create an OpenAI client using the API key
client = OpenAI(api_key=api_key)

# =========================
# 2) Custom pastel styling (CSS injected into Streamlit)
# =========================

# This big multi-line string contains CSS to style the entire Streamlit app:
# background, cards, buttons, sidebar, etc.
PASTEL_CSS = """
<style>
/* Global page background */
[data-testid="stAppViewContainer"] > .main {
    background: radial-gradient(circle at top left, #ffe4f3 0, #f7f5ff 40%, #f5fbff 80%);
    color: #111827;
}

/* Reduce top padding and limit max width for nicer layout */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

/* Hero header (top banner) */
.hero-card {
    background: linear-gradient(135deg, #4f46e5, #ec4899);
    border-radius: 22px;
    padding: 1.6rem 2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 16px 35px rgba(15, 23, 42, 0.35);
    color: #f9fafb;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
}

/* Left side text in hero */
.hero-left h1 {
    font-size: 2rem;
    font-weight: 800;
    margin-bottom: 0.3rem;
}

.hero-left p {
    font-size: 0.95rem;
    opacity: 0.95;
    margin-bottom: 0.75rem;
}

/* Small badges inside hero section */
.hero-badges {
    display: flex;
    gap: 0.4rem;
    flex-wrap: wrap;
}

.hero-badge {
    background: rgba(248, 250, 252, 0.14);
    border-radius: 999px;
    padding: 0.15rem 0.7rem;
    font-size: 0.8rem;
    border: 1px solid rgba(249, 250, 251, 0.28);
}

/* Circle icon on the right side of hero */
.hero-icon {
    font-size: 3rem;
    background: rgba(248, 250, 252, 0.18);
    border-radius: 999px;
    width: 4.5rem;
    height: 4.5rem;
    display: flex;
    align-items: center;
    justify-content: center;
}

/* Generic card style used for input and output sections */
.card {
    background-color: #ffffffdd;
    border-radius: 18px;
    padding: 1.3rem 1.5rem;
    margin-bottom: 1rem;
    box-shadow: 0 8px 22px rgba(15, 23, 42, 0.07);
    border: 1px solid #e5e7eb;
}

/* Section titles (like "1 Paste your study text") */
.section-title {
    font-weight: 700;
    font-size: 1.05rem;
    color: #111827;
    display: flex;
    align-items: center;
    gap: 0.4rem;
    margin-bottom: 0.4rem;
}

/* Number bubble next to section titles */
.section-title-number {
    background: linear-gradient(135deg, #4f46e5, #ec4899);
    color: white;
    border-radius: 999px;
    font-size: 0.85rem;
    padding: 0.15rem 0.55rem;
}

/* Small label pill (not used much, but kept if you want later) */
.label-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.15rem 0.55rem;
    border-radius: 999px;
    font-size: 0.72rem;
    background: #eef2ff;
    color: #4338ca;
}

/* Important alert box style */
.important-alert {
    margin-top: 0.6rem;
    margin-bottom: 1.1rem;
    padding: 0.85rem 1rem;
    border-radius: 16px;
    background: linear-gradient(135deg, #fef3c7, #fee2e2);
    border: 1px solid #fed7aa;
    display: flex;
    align-items: flex-start;
    gap: 0.8rem;
    box-shadow: 0 10px 25px rgba(15, 23, 42, 0.06);
}

/* Circle icon inside the alert */
.important-icon {
    width: 32px;
    height: 32px;
    border-radius: 999px;
    background: #f97316;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fefce8;
    font-weight: 800;
    font-size: 1.1rem;
    flex-shrink: 0;
}

/* Alert title text */
.important-title {
    font-size: 0.9rem;
    font-weight: 700;
    color: #92400e;
    margin-bottom: 0.1rem;
}

/* Alert body text */
.important-text {
    font-size: 0.85rem;
    color: #7c2d12;
}

/* Main generate button styling */
.stButton button {
    background: linear-gradient(135deg, #fb7185, #ec4899);
    color: #f9fafb;
    border-radius: 999px;
    border: none;
    padding: 0.55rem 1.8rem;
    font-weight: 600;
    font-size: 1rem;
    box-shadow: 0 10px 25px rgba(236, 72, 153, 0.35);
}

.stButton button:hover {
    filter: brightness(0.96);
    transform: translateY(-1px);
}

/* Sidebar background and heading styling */
[data-testid="stSidebar"] {
    background: #f5f3ff;
    border-right: 1px solid #e5e7eb;
}

[data-testid="stSidebar"] h2 {
    font-size: 1.15rem;
    margin-bottom: 0.4rem;
}

[data-testid="stSidebar"] .sidebar-subtitle {
    font-size: 0.8rem;
    color: #6b7280;
    margin-bottom: 0.75rem;
}

/* Sidebar labels (for radio, select, sliders) */
section[data-testid="stSidebar"] label {
    font-size: 0.9rem;
}

/* Result header row (title + badge) */
.result-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    margin-bottom: 0.4rem;
}

/* Small badge on result header */
.result-badge {
    font-size: 0.75rem;
    padding: 0.18rem 0.6rem;
    border-radius: 999px;
    background: #ecfdf3;
    color: #166534;
    border: 1px solid #bbf7d0;
}
</style>
"""

# =========================
# 3) Streamlit page configuration
# =========================

# Set the basic page settings: title, icon, and layout width
st.set_page_config(
    page_title="StudyBuddy - LLM Study Assistant",
    page_icon="📚",
    layout="wide",
)

# Inject the custom CSS defined above into the page
st.markdown(PASTEL_CSS, unsafe_allow_html=True)

# =========================
# 4) Sidebar: user controls and settings
# =========================

# Sidebar title and short description
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown(
    '<div class="sidebar-subtitle">Customize what you want the assistant to do with your text.</div>',
    unsafe_allow_html=True,
)

# Main task selector: determines which mode the app will use
task = st.sidebar.selectbox(
    "Choose a task",
    [
        "Summarize the text",
        "Explain in simple words",
        "Generate quiz questions",
        "Translate to another language",
    ],
)

# For summarization only: let user choose between paragraph or bullet-point style
summary_style = None
if task == "Summarize the text":
    summary_style = st.sidebar.radio(
        "Summary format",
        ["Paragraph", "Bullet points"],
        help="Choose how you want the summary to be formatted.",
    )

# Slider to control approximate max words for some tasks
max_words = st.sidebar.slider(
    "Max words in the response (for summary / explanation)",
    min_value=50,
    max_value=400,
    value=200,
    step=50,
)

# For translation: ask which language to translate into
target_language = "English"
if task == "Translate to another language":
    target_language = st.sidebar.text_input(
        "Target language (e.g., Arabic, French, Spanish)",
        "Arabic",
    )

# Extra helper text in the sidebar
st.sidebar.markdown("---")
st.sidebar.markdown(
    """
**Tip:**  
Use short chunks of your PDF or lecture notes for best results.
"""
)

# =========================
# 5) Hero section: main header at the top of the page
# =========================

st.markdown(
    """
<div class="hero-card">
  <div class="hero-left">
    <h1>📚 StudyBuddy – LLM-Powered Study Assistant</h1>
    <p>This app helps students <b>understand, summarize, and review</b> their study material using a Large Language Model (LLM).</p>
    <div class="hero-badges">
      <div class="hero-badge">✅ Summaries</div>
      <div class="hero-badge">✨ Simple explanations</div>
      <div class="hero-badge">📝 Quiz questions</div>
      <div class="hero-badge">🌍 Translations</div>
    </div>
  </div>
  <div class="hero-icon">
    📖
  </div>
</div>
""",
    unsafe_allow_html=True,
)

# =========================
# 6) Important safety notice about data privacy
# =========================

st.markdown(
    """
<div class="important-alert">
  <div class="important-icon">!</div>
  <div class="important-content">
    <div class="important-title">Important</div>
    <div class="important-text">Do not paste confidential or personal data.</div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

# =========================
# 7) Layout: two main columns (left = input, right = output)
# =========================

col_input, col_output = st.columns([1.05, 1])

# ----- Left column: user input & button -----
with col_input:
    # Wrap input area in a styled "card"
    st.markdown('<div class="card">', unsafe_allow_html=True)

    # Section title "1 Paste your study text"
    st.markdown(
        """
<div class="section-title">
  <span class="section-title-number">1</span>
  <span>Paste your study text</span>
</div>
""",
        unsafe_allow_html=True,
    )

    # Text area where the user pastes or types their study material
    user_text = st.text_area(
        "",
        height=240,
        placeholder="Paste a paragraph or page from your notes / book here…",
    )

    # Live word count to help user know how much they pasted
    word_count = len(user_text.split()) if user_text.strip() else 0
    st.caption(
        f"Word count: {word_count}  •  For long PDFs, paste only the important parts."
    )

    # Section title "2 Run the LLM"
    st.markdown(
        """
<div class="section-title" style="margin-top: 0.6rem;">
  <span class="section-title-number">2</span>
  <span>Run the LLM</span>
</div>
""",
        unsafe_allow_html=True,
    )

    # Button that triggers the call to the model
    run_button = st.button("Generate Result")

    # Close the card div
    st.markdown("</div>", unsafe_allow_html=True)

# =========================
# 8) Helper function to call the LLM through OpenAI API
# =========================

def call_llm(prompt: str) -> str:
    """
    Send the constructed prompt to the OpenAI Responses API
    using the gpt-4.1-mini model, and return the text result.

    If there's any error (e.g., network, API key issue),
    return a human-readable error message instead of crashing the app.
    """
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            max_output_tokens=800,
        )
        # Extract the first text output from the response structure
        return response.output[0].content[0].text
    except Exception as e:
        # Show an error message in the UI instead of raising an exception
        return f"⚠️ Error calling the LLM: {e}"


# =========================
# 9) Function to build the prompt depending on selected task
# =========================

def build_prompt(text: str) -> str:
    """
    Build a detailed prompt for the LLM based on:
    - the base study assistant instructions
    - which task is selected (summarize, explain, quiz, translate)
    - user preferences (summary style, max words, target language)
    """

    # Base instructions that always apply
    base_instructions = """
You are an AI study assistant helping a university student.
Follow these rules:
- Use clear, simple language suitable for a university student.
- Use headings and bullet points where appropriate.
- If you are not sure about something, say that you are not sure.
- Do NOT invent citations or fake references.
"""

    # Task-specific instructions
    if task == "Summarize the text":
        if summary_style == "Paragraph":
            # Summarize as 1–2 paragraphs
            task_instructions = f"""
Read the following text and write a clear, coherent summary in about {max_words} words.
Use 1–2 paragraphs. Focus on the main ideas only.

Text:
{text}
"""
        else:
            # Summarize as bullet points
            task_instructions = f"""
Read the following text and summarize the key ideas into concise bullet points.
Write about {max_words} words in total.
Use a markdown bullet list, each bullet containing one important idea.

Text:
{text}
"""

    elif task == "Explain in simple words":
        # Explain content in very simple language with key terms in bold
        task_instructions = f"""
Explain the following text in very simple words as if you are teaching a friend.
Use around {max_words} words.
Highlight key terms in **bold** and give short definitions or examples if needed.

Text:
{text}
"""

    elif task == "Generate quiz questions":
        # Produce exam-style questions + answer key in a consistent markdown format
        task_instructions = f"""
From the following text, create exam-style questions in clear markdown format.

Format the output exactly like this:
- A section titled "Multiple-Choice Questions"
- Then 5 questions labeled Q1, Q2, ..., each with options A), B), C), D) on separate lines.
- A section titled "Short-Answer Questions"
- Then 3 questions labeled Q6, Q7, Q8.
-  A section titled "Answer Key"
   - For Q1–Q5, write the correct option letter, e.g. "Q1: B".
   - For Q6–Q8, write a short model answer sentence, e.g. "Q6: Because …".
   - Make sure the answer key includes answers for **all** questions Q1–Q8.

Make sure the questions are clear and directly based on the text.

Text:
{text}
"""

    else:  # "Translate to another language"
        # Translate only, with no extra explanations
        task_instructions = f"""
Translate the following text into {target_language}.
Keep the meaning correct and the style academic if possible.
Do not add explanation, only provide the translation.

Text:
{text}
"""

    # Combine base instructions + task-specific instructions into a single prompt
    return base_instructions + "\n" + task_instructions


# =========================
# 10) Right column: display result or instructions
# =========================

with col_output:
    # Wrap output section in a card
    st.markdown('<div class="card">', unsafe_allow_html=True)

    if run_button:
        # If user clicked "Generate Result"
        if not user_text.strip():
            # No text pasted -> show a warning instead of calling the model
            st.warning("Please paste some text first.")
        else:
            # Show a spinner while the model is thinking
            with st.spinner("Thinking and preparing your study help…"):
                prompt = build_prompt(user_text)
                output = call_llm(prompt)

            # Result header with badge
            st.markdown(
                """
<div class="result-header">
  <h3>✨ Result</h3>
  <span class="result-badge">AI-assisted • Review before using</span>
</div>
""",
                unsafe_allow_html=True,
            )

            # Display the LLM output (markdown supported)
            st.markdown(output)

            # Responsible AI notice under every result
            st.markdown("---")
            st.markdown(
                """
**Responsible AI notice**  
- Always double-check the generated content with your textbook.  
- Do not submit this output directly as your assignment.  
- The model may sometimes make mistakes.
"""
            )
    else:
        # Initial state before clicking the button: show friendly instructions
        st.markdown(
            """
<h3>✨ Result will appear here</h3>
<p style="font-size: 0.9rem; color: #6b7280;">
Paste some text on the left, choose your task from the sidebar, and click <b>Generate Result</b>.
</p>
""",
            unsafe_allow_html=True,
        )

    # Close the card div
    st.markdown("</div>", unsafe_allow_html=True)
