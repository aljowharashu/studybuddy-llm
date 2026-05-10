# 📘 StudyBuddy – LLM-Powered Study Assistant

## Overview
StudyBuddy is an AI-powered educational web application designed to help students study more effectively using Large Language Models (LLMs). The system allows users to summarize text, generate interactive quizzes, explain difficult topics in simple language, and translate study materials into different languages.

The project was developed as part of the Selected Topics course in the Computer Science Department.

---

## Features
- 📄 Text Summarization
- ✨ Simple Explanations
- 🧠 Interactive Quiz Generation
- ✅ Quiz Evaluation with Score
- 🌍 Translation Support
- 🎨 Modern Blue-Themed User Interface

---

## Technologies Used
- Python
- Streamlit
- OpenRouter API
- Git & GitHub
- Environment Variables (.env)

---

## Project Structure

```text
studybuddy-llm/
│
├── app.py
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/studybuddy-llm.git
```

### 2. Open project folder

```bash
cd studybuddy-llm
```

### 3. Create virtual environment

```bash
python -m venv .venv
```

### 4. Activate virtual environment

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file and add:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

## Run the Application

```bash
streamlit run app.py
```

---

## How It Works
The user enters study text into the application. The selected task is sent to the LLM through the OpenRouter API. The model processes the request and returns generated educational content such as summaries, explanations, translations, or quiz questions.

For quizzes, the application allows students to answer questions interactively and receive instant feedback with scores and correct answers.

---

## Future Improvements
- PDF upload support
- Dark mode
- Voice input
- Save quiz history
- More customization options

---

## Authors
-Aljowhara hassan 
-Ghadah al-mutairi 

---

## License
This project is for educational purposes only.
