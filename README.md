# StudyBuddy – LLM-Powered Study Assistant

## Overview
StudyBuddy is a web-based study assistant powered by a Large Language Model (LLM).
The application helps students understand, summarize, and review their study materials efficiently.
Users can paste academic text and select different tasks such as summarization, explanation, quiz generation, or translation.
The system is designed with a clean and user-friendly interface to support effective learning.

---

## Problem Definition
Students often face long and complex study materials that require significant time and effort to understand.
Manual summarization is time-consuming and inefficient, and exam preparation without practice tools can be challenging.
There is a need for an intelligent system that simplifies learning and supports better study outcomes.

---

## Project Objectives
- Design and develop an AI-powered study assistant using a Large Language Model.
- Help students understand complex study material easily.
- Automatically summarize long text in paragraph or bullet-point format.
- Generate exam-style quizzes to support exam preparation.
- Enable translation of study material into other languages.
- Demonstrate practical usage of LLM APIs in a real-world application.

---

## Key Features
- Paragraph and bullet-point text summarization.
- Simple explanation of complex topics.
- Exam-style quiz generation (multiple choice and short-answer questions).
- Text translation between languages.
- Clean and intuitive user interface built using Streamlit.

---

## System Overview
1. The user pastes study text through a web-based interface.
2. Streamlit is used to handle user interaction and display results.
3. Based on the selected task, a structured prompt is dynamically generated.
4. The request is sent to the OpenAI API, which processes it using an LLM.
5. The response is formatted clearly and displayed to the user.

---

## Technologies Used
- Python
- Streamlit (User Interface)
- OpenAI API (Large Language Model)
- Git and GitHub (Version Control)
- python-dotenv (Environment Variable Management)

---

## Responsible AI Practices
- Users are warned not to enter personal or sensitive data.
- AI-generated content is intended as assistance and should be verified before use.
- Errors are handled gracefully to ensure system stability.
- API keys are stored securely using environment variables.
- Outputs are structured clearly for readability and usability.

---

## Installation and Setup

1. Clone the repository:

2. Navigate to the project folder.

3. Create a virtual environment:

4. Activate the virtual environment:

5. Install required dependencies:

6. Create a `.env` file and add your OpenAI API key:

7. Run the application using streamlit

---

## Demo
The application provides a live demonstration where users can:
- Paste academic text
- Select a task (summarization, explanation, quiz generation, or translation)
- Generate and view AI-powered results in real time

---

## Team Members
- Roaa Radi – 221220312  
- Tyea Alrousan – 221220418  

---

## Conclusion
StudyBuddy demonstrates how Large Language Models can be effectively applied in educational tools.
The project fulfills all requirements by providing a functional, user-friendly, and responsible AI-powered application
that enhances student learning and exam preparation.
