import streamlit as st
import os

from database import init_db

from modules.dashboard_page import show_dashboard
from modules.task_manager_page import show_task_manager
from modules.planner_page import show_planner
from modules.reminder_page import show_reminders
from modules.timer_page import show_timer
from modules.profile_page import show_profile


# ===================================
# DATABASE
# ===================================

init_db()


# ===================================
# PAGE CONFIG
# ===================================

st.set_page_config(
    page_title="StudyPilot AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items=None
)


# ===================================
# CSS
# ===================================

if os.path.exists("style.css"):

    with open("style.css") as f:

        st.markdown(

            f"<style>{f.read()}</style>",

            unsafe_allow_html=True

        )


# ===================================
# SESSION
# ===================================

if "profile" not in st.session_state:

    st.session_state.profile = {

        "name":"Student",

        "avatar":"",

        "theme":"Ocean Blue"

    }


profile = st.session_state.profile

student = profile.get(

    "name",

    "Student"

)

avatar = profile.get(

    "avatar",

    ""
)
# ===================================
# SIDEBAR
# ===================================

with st.sidebar:

    st.markdown("## 🎓 StudyPilot AI")

    if avatar != "" and os.path.exists(avatar):

        st.image(
            avatar,
            width=130
        )

    else:

        st.image(
            "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
            width=130
        )

    st.markdown(f"### 👋 Welcome")

    st.success(student)

    st.markdown("---")

    st.markdown("### 📂 Navigation")

    page = st.radio(

        "",

        [

            "🏠 Dashboard",

            "📝 Task Manager",

            "🤖 AI Planner",

            "🔔 Reminders",

            "🍅 Focus Timer",

            "👤 Profile"

        ]

    )

    st.markdown("---")

    st.markdown("### 🎨 Current Theme")

    st.info(profile.get("theme", "Ocean Blue"))

    st.markdown("---")

    st.markdown("### 📊 Quick Stats")

    from database import get_all_tasks

    tasks = get_all_tasks()

    total = len(tasks)

    completed = len(

        [

            t for t in tasks

            if t[7] == "Completed"

        ]

    )

    pending = total - completed

    st.metric(

        "📚 Total Tasks",

        total

    )

    st.metric(

        "⌛ Pending",

        pending

    )

    st.metric(

        "✅ Completed",

        completed

    )

    st.markdown("---")

    st.markdown(
        """
### 🚀 Version

StudyPilot AI

Version **2.0 Premium**

Powered by **Gemini AI**
"""
    )
# ===================================
# HEADER
# ===================================

header_left, header_center, header_right = st.columns([6, 2, 2])

with header_left:

    st.markdown(f"""
# 🎓 StudyPilot AI

Welcome back,
**{student}** 👋

Stay focused.
Complete your goals.
Build your future.
""")

with header_center:

    st.metric(

        "📅 Today",

        __import__("datetime").datetime.now().strftime("%d %b %Y")

    )

with header_right:

    notification_count = pending

    st.metric(

        "🔔 Notifications",

        notification_count

    )

st.markdown("---")

# ===================================
# PAGE ROUTING
# ===================================

if page == "🏠 Dashboard":

    show_dashboard()

elif page == "📝 Task Manager":

    show_task_manager()

elif page == "🤖 AI Planner":

    show_planner()

elif page == "🔔 Reminders":

    show_reminders()

elif page == "🍅 Focus Timer":

    show_timer()

elif page == "👤 Profile":

    show_profile()

st.markdown("---")

# ===================================
# HOME FOOTER
# ===================================

footer1, footer2, footer3 = st.columns(3)

with footer1:

    st.info(
        "📚 Organize your studies efficiently."
    )

with footer2:

    st.info(
        "🤖 Powered by Gemini AI."
    )

with footer3:

    st.info(
        "🎯 Stay consistent every day."
    )

st.markdown("---")

# ===================================
# MOTIVATION
# ===================================

quotes = [

    "🌟 Success is built one study session at a time.",

    "📖 Every page you read is progress.",

    "🚀 Stay disciplined and your future will thank you.",

    "💪 Consistency beats motivation.",

    "🎯 Focus today. Celebrate tomorrow."

]

quote = quotes[completed % len(quotes)]

st.success(quote)
# ===================================
# SETTINGS
# ===================================

with st.expander("⚙️ Application Settings"):

    st.markdown("### 🎨 Theme")

    st.write(f"Current Theme : **{profile.get('theme','Ocean Blue')}**")

    st.markdown("---")

    st.markdown("### 📊 Application Information")

    st.write("Application : StudyPilot AI")

    st.write("Version : 2.0 Premium")

    st.write("Framework : Streamlit")

    st.write("AI Model : Gemini 2.5 Flash")

    st.write("Database : SQLite")

    st.markdown("---")

    st.markdown("### 🚀 Features")

    features = [

        "✅ Smart Dashboard",

        "✅ AI Task Manager",

        "✅ AI Study Planner",

        "✅ Reminder Center",

        "✅ Pomodoro Timer",

        "✅ Student Profile",

        "✅ Analytics",

        "✅ Study Streak",

        "✅ Flashcards",

        "✅ Quiz Generator",

        "✅ AI Mentor"

    ]

    for feature in features:

        st.write(feature)

st.markdown("---")

# ===================================
# APPLICATION ANALYTICS
# ===================================

st.markdown("## 📈 Application Summary")

summary1, summary2, summary3, summary4 = st.columns(4)

with summary1:

    st.metric(

        "📚 Total Tasks",

        total

    )

with summary2:

    completion = 0

    if total > 0:

        completion = int(

            (completed / total) * 100

        )

    st.metric(

        "✅ Completion",

        f"{completion}%"

    )

with summary3:

    st.metric(

        "🔔 Pending",

        pending

    )

with summary4:

    streak = min(completed, 30)

    st.metric(

        "🔥 Streak",

        f"{streak} Days"

    )

st.progress(completion / 100)

st.markdown("---")

# ===================================
# DEVELOPER INFO
# ===================================

st.markdown("## 💻 Developer")

st.info(
"""
StudyPilot AI

An AI-powered student productivity platform built using:

• Streamlit

• Gemini AI

• SQLite

• Python

Created for Hackathon 2026
"""
)

st.markdown("---")

# ===================================
# FOOTER
# ===================================

st.markdown(
"""
<div style="

text-align:center;

padding:30px;

border-radius:15px;

background:#0f172a;

color:white;

">

<h2>🎓 StudyPilot AI</h2>

<p>

Plan Smarter • Study Better • Achieve More

</p>

<p>

Powered by ❤️ Streamlit + Gemini AI

</p>

<p>

Version 2.0 Premium

</p>

</div>
""",
unsafe_allow_html=True
)