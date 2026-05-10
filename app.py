import os
import json
import re
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# =========================
# API SETUP
# =========================

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    st.error("OPENROUTER_API_KEY not found in .env file")
    st.stop()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📘",
    layout="wide"
)

# =========================
# CSS DESIGN
# =========================

CSS = """
<style>

[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #eef7ff 0%, #f8fbff 45%, #eaf6ff 100%);
}

.block-container {
    padding-top: 0rem;
    max-width: 1180px;
}
header {
    visibility: hidden;
}

.main {
    padding-top: 0rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #e0f2fe, #f8fbff);
    border-right: 1px solid #bfdbfe;
}

.hero-card {
    background: linear-gradient(135deg, #2563eb, #38bdf8);
    border-radius: 28px;
    padding: 2rem 2.4rem;
    margin-bottom: 1.2rem;
    color: white;
    box-shadow: 0 18px 45px rgba(37,99,235,0.25);
}

.hero-card h1 {
    color: white;
    font-size: 2.4rem;
    margin-bottom: 0.3rem;
}

.info-strip {
    background: #dbeafe;
    color: #1e40af;
    padding: 0.9rem 1.1rem;
    border-radius: 18px;
    border: 1px solid #bfdbfe;
    margin-bottom: 1.3rem;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #dbeafe;
    border-radius: 24px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.07);
    background: white;
}

.stTextArea textarea {
    background: #f8fbff;
    border: 1.5px solid #bfdbfe;
    border-radius: 16px;
    color: #0f172a;
    font-size: 0.95rem;
}

.stButton button {
    background: linear-gradient(135deg, #2563eb, #0ea5e9);
    color: white;
    border: none;
    border-radius: 16px;
    padding: 0.8rem 1.6rem;
    font-weight: 800;
    font-size: 1rem;
    transition: 0.25s ease;
    box-shadow: 0 12px 25px rgba(37,99,235,0.25);
}

.stButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 16px 32px rgba(37,99,235,0.35);
}

.metric-card {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 18px;
    padding: 1rem;
    text-align: center;
}

.metric-card h3 {
    color: #2563eb;
    margin: 0;
    font-size: 1.4rem;
}

.metric-card p {
    margin: 0;
    color: #64748b;
    font-size: 0.85rem;
}

.quiz-box {
    background: #f8fbff;
    border: 1px solid #bfdbfe;
    padding: 1.1rem;
    border-radius: 20px;
    margin-bottom: 1rem;
}

.correct-box {
    background: linear-gradient(135deg, #dcfce7, #bbf7d0);
    border: 1px solid #22c55e;
    color: #166534;
    padding: 1rem;
    border-radius: 18px;
    margin-bottom: 1rem;
}

.wrong-box {
    background: linear-gradient(135deg, #fee2e2, #fecaca);
    border: 1px solid #ef4444;
    color: #991b1b;
    padding: 1rem;
    border-radius: 18px;
    margin-bottom: 1rem;
}

</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================

st.sidebar.title("⚙️ Settings")

task = st.sidebar.selectbox(
    "Choose a task",
    [
        "Summarize the text",
        "Explain in simple words",
        "Generate quiz questions",
        "Translate to another language"
    ]
)

summary_style = None

if task == "Summarize the text":
    summary_style = st.sidebar.radio(
        "Summary format",
        ["Paragraph", "Bullet points"]
    )

max_words = st.sidebar.slider(
    "Max words",
    50,
    400,
    200,
    50
)

target_language = "Arabic"

if task == "Translate to another language":
    target_language = st.sidebar.text_input(
        "Target language",
        "Arabic"
    )

st.sidebar.markdown("---")
st.sidebar.info("Use short study text for better results.")

# =========================
# HERO
# =========================

st.markdown("""
<div class="hero-card">
    <h1>📘 StudyBuddy</h1>
    <p style="font-size:18px;">Your AI-Powered Study Assistant</p>
    <p>✅ Summaries &nbsp;&nbsp; ✨ Simple Explanations &nbsp;&nbsp; 🧠 Interactive Quizzes &nbsp;&nbsp; 🌍 Translation</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="info-strip">
    🔒 Do not paste confidential or personal information.
</div>
""", unsafe_allow_html=True)

# =========================
# FUNCTIONS
# =========================

def call_llm(prompt: str):
    try:
        response = client.chat.completions.create(
            model="openrouter/auto",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"⚠️ Error calling the LLM: {e}"


def extract_json(text):
    try:
        return json.loads(text)

    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)

        if match:
            try:
                return json.loads(match.group())
            except:
                return None

    return None


def build_prompt(text: str):
    base = """
You are an AI study assistant helping a university student.
Use simple academic English.
Do not invent information.
"""

    if task == "Summarize the text":
        if summary_style == "Paragraph":
            return base + f"""
Summarize this text in about {max_words} words using paragraphs.

Text:
{text}
"""
        else:
            return base + f"""
Summarize this text in clear bullet points.

Text:
{text}
"""

    elif task == "Explain in simple words":
        return base + f"""
Explain this text in very simple words.
Use headings, bullet points, and short examples.

Text:
{text}
"""

    elif task == "Generate quiz questions":
        return f"""
Create 5 multiple-choice questions from this text.

Return ONLY valid JSON.
Do not include markdown.
Do not include ```json.

Use this exact format:

{{
  "questions": [
    {{
      "question": "Question text",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": "Correct option text",
      "explanation": "Short explanation"
    }}
  ]
}}

Text:
{text}
"""

    else:
        return base + f"""
Translate this text into {target_language}.
Only give the translation.

Text:
{text}
"""

# =========================
# MAIN LAYOUT
# =========================

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    with st.container(border=True):
        st.subheader("📝 Study Input")
        st.caption("Paste your notes, lecture text, or paragraph here.")

        user_text = st.text_area(
            "Study text",
            height=260,
            placeholder="Paste your lecture notes here..."
        )

        word_count = len(user_text.split()) if user_text.strip() else 0

        m1, m2 = st.columns(2)

        with m1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{word_count}</h3>
                <p>Words</p>
            </div>
            """, unsafe_allow_html=True)

        with m2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{task.split()[0]}</h3>
                <p>Selected Task</p>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        run_button = st.button("✨ Generate Result")

with col2:
    with st.container(border=True):
        st.subheader("✨ AI Result")
        st.caption("Your generated output will appear here.")

        if run_button:
            if not user_text.strip():
                st.warning("Please paste some text first.")

            else:
                with st.spinner("Generating result..."):
                    prompt = build_prompt(user_text)
                    output = call_llm(prompt)

                if task == "Generate quiz questions":
                    quiz_data = extract_json(output)

                    if quiz_data and "questions" in quiz_data:
                        st.session_state.quiz_questions = quiz_data["questions"]
                        st.success("Quiz generated successfully! Answer it below.")
                    else:
                        st.error("Quiz format error. Try again.")
                        st.write(output)

                else:
                    st.markdown(output)

        else:
            st.info("Click Generate Result to start.")

# =========================
# INTERACTIVE QUIZ
# =========================

if task == "Generate quiz questions" and "quiz_questions" in st.session_state:
    st.write("")

    with st.container(border=True):
        st.header("🧠 Interactive Quiz Challenge")
        st.caption("Choose your answers, then submit to see your score.")

        user_answers = []

        with st.form("quiz_form"):
            for i, q in enumerate(st.session_state.quiz_questions):
                st.markdown('<div class="quiz-box">', unsafe_allow_html=True)
                st.markdown(f"### Q{i+1}: {q['question']}")

                answer = st.radio(
                    "Choose your answer:",
                    q["options"],
                    key=f"quiz_{i}"
                )

                user_answers.append(answer)
                st.markdown("</div>", unsafe_allow_html=True)

            submit_quiz = st.form_submit_button("Submit Quiz")

        if submit_quiz:
            score = 0
            total = len(st.session_state.quiz_questions)

            st.subheader("📊 Quiz Result")

            for i, q in enumerate(st.session_state.quiz_questions):
                correct_answer = q["answer"]
                user_answer = user_answers[i]

                if user_answer == correct_answer:
                    score += 1

                    st.markdown(f"""
                    <div class="correct-box">
                    ✅ <b>Q{i+1}: Correct!</b><br>
                    Correct answer: {correct_answer}
                    </div>
                    """, unsafe_allow_html=True)

                else:
                    st.markdown(f"""
                    <div class="wrong-box">
                    ❌ <b>Q{i+1}: Wrong</b><br>
                    Your answer: {user_answer}<br>
                    Correct answer: {correct_answer}<br>
                    Explanation: {q['explanation']}
                    </div>
                    """, unsafe_allow_html=True)

            percentage = round((score / total) * 100)

            st.success(f"Your score: {score}/{total} = {percentage}%")
            st.progress(percentage / 100)

            if percentage >= 80:
                st.balloons()
                st.info("Excellent work! 🎉")
            elif percentage >= 50:
                st.info("Good job! Review the wrong answers.")
            else:
                st.warning("You need more revision. Try again.")