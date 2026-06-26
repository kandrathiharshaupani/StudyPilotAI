import streamlit as st
from datetime import datetime, timedelta
import pandas as pd

from database import get_all_tasks
from gemini_agent import ask_gemini


def show_planner():

    st.markdown("""
    <div class="main-title">
        🤖 AI Study Planner
    </div>

    <div class="sub-title">
        Your intelligent study mentor powered by Gemini AI.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    profile = st.session_state.get("profile", {})

    student = profile.get("name", "Student")

    st.success(f"Welcome {student}! Let's create your perfect study plan.")

    st.markdown("---")

    # ===================================
    # DAILY DETAILS
    # ===================================

    st.markdown("## 📅 Today's Study Details")

    col1, col2 = st.columns(2)

    with col1:

        study_hours = st.slider(

            "Available Study Hours",

            1,

            12,

            4

        )

        energy = st.selectbox(

            "Energy Level",

            [

                "High",

                "Medium",

                "Low"

            ]

        )

    with col2:

        mood = st.selectbox(

            "Current Mood",

            [

                "Focused",

                "Normal",

                "Tired",

                "Stressed"

            ]

        )

        difficulty = st.selectbox(

            "Preferred Difficulty",

            [

                "Easy",

                "Medium",

                "Hard"

            ]

        )

    st.markdown("---")

    # ===================================
    # SUBJECTS
    # ===================================

    st.markdown("## 📚 Subjects")

    subjects = st.multiselect(

        "Choose Subjects",

        [

            "Programming",

            "Data Structures",

            "DBMS",

            "Operating Systems",

            "Computer Networks",

            "AI",

            "Mathematics",

            "Projects",

            "Hackathon"

        ]

    )

    st.markdown("---")

    # ===================================
    # GOAL
    # ===================================

    goal = st.text_area(

        "🎯 Today's Goal",

        placeholder="Example: Complete DBMS Assignment and revise Unit 3"

    )

    st.markdown("---")

    # ===================================
    # GENERATE BUTTON
    # ===================================

    generate = st.button(

        "🚀 Generate AI Study Plan",

        use_container_width=True

    )
    # ===================================
    # AI NOTES ASSISTANT
    # ===================================

    st.markdown("## 📄 AI Notes Assistant")

    notes = st.text_area(
        "Paste your notes here",
        height=250,
        placeholder="Paste your class notes here..."
    )

    if st.button("📄 Summarize Notes"):

        if notes.strip() == "":

            st.warning("Please paste your notes.")

        else:

            with st.spinner("🤖 Gemini AI is analyzing your notes..."):

                prompt = f"""
You are an expert AI Study Assistant.

Read these notes carefully.

Generate:

1. 📘 Summary

2. 📌 Important Topics

3. ⭐ Key Concepts

4. 📚 Important Definitions

5. 🎯 Revision Tips

6. ❓ 10 Expected Exam Questions

Notes:

{notes}
"""

                summary = ask_gemini(prompt)

                st.markdown("### 📘 AI Summary")

                st.write(summary)

    st.markdown("---")

    # ===================================
    # AI QUIZ GENERATOR
    # ===================================

    st.markdown("## ❓ AI Quiz Generator")

    quiz_topic = st.text_input(
        "Quiz Topic",
        key="quiz_topic"
    )

    if st.button("🎯 Generate Quiz"):

        if quiz_topic.strip() == "":

            st.warning("Please enter a topic.")

        else:

            prompt = f"""
Generate 10 MCQs.

Topic:

{quiz_topic}

For every question provide:

Question

A)

B)

C)

D)

Correct Answer

Explanation
"""

            quiz = ask_gemini(prompt)

            st.markdown("### 📝 Quiz")

            st.write(quiz)

    st.markdown("---")

    # ===================================
    # FLASHCARD GENERATOR
    # ===================================

    st.markdown("## 🧠 AI Flashcards")

    flash_topic = st.text_input(
        "Flashcard Topic",
        key="flashcards"
    )

    if st.button("📚 Generate Flashcards"):

        if flash_topic.strip() == "":

            st.warning("Please enter a topic.")

        else:

            prompt = f"""
Generate study flashcards.

Topic:

{flash_topic}

Format:

Question

Answer

Keep answers short.
"""

            flashcards = ask_gemini(prompt)

            st.markdown("### 📖 Flashcards")

            st.write(flashcards)

    st.markdown("---")
    # ===================================
    # STUDY ANALYTICS
    # ===================================

    st.markdown("## 📊 Study Analytics")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "📚 Subjects Selected",
            len(subjects)
        )

    with col2:

        st.metric(
            "⏰ Study Hours",
            study_hours
        )

    with col3:

        productivity = min(study_hours * 15, 100)

        st.metric(
            "🚀 Productivity",
            f"{productivity}%"
        )

    st.progress(productivity / 100)

    st.markdown("---")

    # ===================================
    # REVISION PLANNER
    # ===================================

    st.markdown("## 📅 Revision Planner")

    if len(subjects) > 0:

        revision_data = []

        today = datetime.today()

        for i, subject in enumerate(subjects):

            revision_day = today + timedelta(days=i)

            revision_data.append({

                "Date": revision_day.strftime("%d-%m-%Y"),

                "Subject": subject,

                "Duration": "1 Hour"

            })

        revision_df = pd.DataFrame(revision_data)

        st.dataframe(
            revision_df,
            use_container_width=True
        )

    else:

        st.info("Select subjects to generate a revision plan.")

    st.markdown("---")

    # ===================================
    # AI MENTOR
    # ===================================

    st.markdown("## 🤖 AI Mentor")

    if st.button(
        "💡 Get AI Mentor Advice",
        use_container_width=True
    ):

        mentor_prompt = f"""
You are an experienced AI Study Mentor.

Student Name: {student}

Available Study Hours: {study_hours}

Subjects:
{', '.join(subjects)}

Today's Goal:
{goal}

Provide:

1. Personalized Study Advice

2. Time Management Tips

3. Motivation

4. Healthy Study Habits

5. Productivity Tips

6. One motivational quote.
"""

        with st.spinner("Gemini AI is thinking..."):

            mentor_response = ask_gemini(mentor_prompt)

        st.success("Advice Generated Successfully!")

        st.write(mentor_response)

    st.markdown("---")

    # ===================================
    # DOWNLOAD STUDY PLAN
    # ===================================

    st.markdown("## 📤 Download Study Plan")

    export_text = f"""
StudyPilot AI

Student : {student}

Study Hours : {study_hours}

Subjects :

{', '.join(subjects)}

Today's Goal :

{goal}

Generated using Gemini AI.
"""

    st.download_button(

        "📄 Download Study Plan",

        export_text,

        file_name="StudyPlan.txt",

        mime="text/plain"

    )

    st.markdown("---")

    # ===================================
    # QUICK ACTIONS
    # ===================================

    st.markdown("## ⚡ Quick Actions")

    q1, q2, q3 = st.columns(3)

    with q1:

        if st.button("📝 Open Task Manager"):

            st.info("Open Task Manager from the sidebar.")

    with q2:

        if st.button("⏰ Open Study Timer"):

            st.info("Open the Timer page.")

    with q3:

        if st.button("👤 Open Profile"):

            st.info("Open your Profile page.")

    st.markdown("---")

    # ===================================
    # DAILY MOTIVATION
    # ===================================

    st.markdown("## 🌟 Daily Motivation")

    motivation_quotes = [

        "Every small study session builds a brighter future.",

        "Success is created by consistency, not perfection.",

        "Stay focused today so your future self will thank you.",

        "Dream big, study smart, and never give up.",

        "Knowledge grows every time you open a book."

    ]

    quote = motivation_quotes[
        len(subjects) % len(motivation_quotes)
    ]

    st.info(quote)

    st.markdown("---")

    # ===================================
    # PREMIUM FOOTER
    # ===================================

    st.markdown(
        """
<div style="
text-align:center;
padding:25px;
color:#9ca3af;
font-size:14px;
">

🚀 <b>StudyPilot AI</b><br>

AI Powered Student Productivity Platform

Built using ❤️ Streamlit + Gemini AI

Version 2.0

</div>
""",
        unsafe_allow_html=True
    )    