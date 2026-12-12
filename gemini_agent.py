import os
import google.generativeai as genai
import streamlit as st

# =====================================
# GEMINI CONFIGURATION
# =====================================

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Gemini API key is missing. Please configure GEMINI_API_KEY.")
    st.stop()

genai.configure(api_key=API_KEY)

# =====================================
# MODEL
# =====================================

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash"
)

# =====================================
# MAIN AI FUNCTION
# =====================================

def ask_gemini(prompt):

    try:

        response = model.generate_content(prompt)

        if response.text:

            return response.text

        return "No response generated."

    except Exception as e:

        return f"❌ Gemini Error:\n{str(e)}"
# =====================================
# STUDY PLANNER
# =====================================

def generate_study_plan(
    student_name,
    subjects,
    study_hours,
    goal,
    energy,
    mood
):

    prompt = f"""
You are StudyPilot AI.

Student Name:
{student_name}

Subjects:
{', '.join(subjects)}

Available Study Hours:
{study_hours}

Energy Level:
{energy}

Mood:
{mood}

Goal:
{goal}

Generate:

1. Complete Daily Study Plan

2. Time Allocation

3. Break Schedule

4. Difficult Topics First

5. Revision Plan

6. Productivity Tips

7. Motivation

Use proper headings.
"""

    return ask_gemini(prompt)


# =====================================
# NOTES ASSISTANT
# =====================================

def summarize_notes(notes):

    prompt = f"""
You are an AI Study Assistant.

Read these notes carefully.

Generate:

1. Summary

2. Important Topics

3. Key Concepts

4. Important Definitions

5. Revision Tips

6. 10 Expected Exam Questions

Notes:

{notes}
"""

    return ask_gemini(prompt)


# =====================================
# QUIZ GENERATOR
# =====================================

def generate_quiz(topic):

    prompt = f"""
Generate 10 Multiple Choice Questions.

Topic:

{topic}

Each question must contain:

Question

A)

B)

C)

D)

Correct Answer

Explanation
"""

    return ask_gemini(prompt)


# =====================================
# FLASHCARDS
# =====================================

def generate_flashcards(topic):

    prompt = f"""
Generate study flashcards.

Topic:

{topic}

Format:

Question

Answer

Keep answers short and easy.
"""

    return ask_gemini(prompt)


# =====================================
# MOTIVATION
# =====================================

def generate_motivation():

    prompt = """
Give one motivational quote for students.

Also provide one practical productivity tip.

Keep the response under 120 words.
"""

    return ask_gemini(prompt)
# =====================================
# AI MENTOR
# =====================================

def get_ai_mentor(student_name, subjects, goal):

    prompt = f"""
You are an experienced AI Mentor.

Student Name:
{student_name}

Subjects:
{', '.join(subjects)}

Goal:
{goal}

Provide:

1. Personalized advice
2. Time management tips
3. Study strategy
4. Common mistakes to avoid
5. Motivation
6. One inspirational quote

Keep the response friendly and practical.
"""

    return ask_gemini(prompt)


# =====================================
# TASK PRIORITIZER
# =====================================

def prioritize_tasks(task_list):

    prompt = f"""
You are an AI Productivity Assistant.

Arrange these tasks in the best order.

Tasks:

{task_list}

Prioritize based on:

• Deadline
• Difficulty
• Importance
• Study efficiency

Explain why.
"""

    return ask_gemini(prompt)


# =====================================
# EXAM PREPARATION GUIDE
# =====================================

def exam_preparation(subject):

    prompt = f"""
Create an exam preparation guide.

Subject:

{subject}

Include:

1. Important Topics
2. Revision Strategy
3. Study Schedule
4. Common Questions
5. Final Day Tips
"""

    return ask_gemini(prompt)


# =====================================
# ASSIGNMENT HELPER
# =====================================

def assignment_helper(topic):

    prompt = f"""
Help a student complete an assignment.

Topic:

{topic}

Generate:

1. Explanation

2. Key Points

3. Structure

4. References

5. Conclusion

Do not copy from websites.
"""

    return ask_gemini(prompt)


# =====================================
# DAILY CHALLENGE
# =====================================

def daily_challenge():

    prompt = """
Generate one daily learning challenge for a college student.

Include:

• Challenge

• Difficulty

• Estimated Time

• Learning Outcome

Keep it short.
"""

    return ask_gemini(prompt)


# =====================================
# FUTURE CHATBOT SUPPORT
# =====================================

def chat_with_ai(message):

    prompt = f"""
You are StudyPilot AI.

Answer the student's question clearly.

Question:

{message}

Explain in simple language.

If applicable, provide examples.
"""

    return ask_gemini(prompt)