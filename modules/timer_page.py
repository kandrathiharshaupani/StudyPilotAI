import streamlit as st
import time
from datetime import datetime


def show_timer():

    st.markdown("""
    <div class='main-title'>
        🍅 Study Focus Timer
    </div>

    <div class='sub-title'>
        Improve concentration using the Pomodoro Technique.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ===================================
    # SESSION SETTINGS
    # ===================================

    st.markdown("## ⚙️ Timer Settings")

    c1, c2 = st.columns(2)

    with c1:

        study_minutes = st.slider(

            "Study Session (Minutes)",

            15,

            90,

            25

        )

    with c2:

        break_minutes = st.slider(

            "Break Time (Minutes)",

            5,

            30,

            5

        )

    st.markdown("---")

    # ===================================
    # SESSION INFO
    # ===================================

    st.markdown("## 📊 Today's Focus")

    m1, m2, m3 = st.columns(3)

    with m1:

        st.metric(

            "🍅 Study Time",

            f"{study_minutes} min"

        )

    with m2:

        st.metric(

            "☕ Break",

            f"{break_minutes} min"

        )

    with m3:

        total_cycle = study_minutes + break_minutes

        st.metric(

            "🔁 Total Cycle",

            f"{total_cycle} min"

        )

    st.markdown("---")

    # ===================================
    # START TIMER
    # ===================================

    st.markdown("## ▶️ Pomodoro Timer")

    start_timer = st.button(

        "▶️ Start Study Session",

        use_container_width=True

    )

    timer_placeholder = st.empty()
    progress_bar = st.progress(0)

    # ===================================
    # START STUDY SESSION
    # ===================================

    if start_timer:

        total_seconds = study_minutes * 60

        for remaining in range(total_seconds, 0, -1):

            minutes = remaining // 60
            seconds = remaining % 60

            timer_placeholder.markdown(
                f"""
                <h1 style='text-align:center;color:#2563eb;'>
                📚 {minutes:02}:{seconds:02}
                </h1>
                """,
                unsafe_allow_html=True
            )

            progress = (
                (total_seconds - remaining)
                / total_seconds
            )

            progress_bar.progress(progress)

            time.sleep(1)

        progress_bar.progress(1.0)

        st.success("🎉 Study Session Completed!")

        st.balloons()

        # ===================================
        # BREAK TIMER
        # ===================================

        st.info("☕ Time for a Break!")

        break_seconds = break_minutes * 60

        for remaining in range(break_seconds, 0, -1):

            minutes = remaining // 60
            seconds = remaining % 60

            timer_placeholder.markdown(
                f"""
                <h1 style='text-align:center;color:green;'>
                ☕ {minutes:02}:{seconds:02}
                </h1>
                """,
                unsafe_allow_html=True
            )

            time.sleep(1)

        st.success("✅ Break Finished!")

    st.markdown("---")

    # ===================================
    # QUICK PRESETS
    # ===================================

    st.markdown("## ⚡ Quick Timer Presets")

    p1, p2, p3 = st.columns(3)

    with p1:

        if st.button("🍅 25/5"):

            st.info("Classic Pomodoro: 25 min study + 5 min break")

    with p2:

        if st.button("📚 50/10"):

            st.info("Deep Focus: 50 min study + 10 min break")

    with p3:

        if st.button("🔥 90/15"):

            st.info("Intensive Study: 90 min study + 15 min break")

    st.markdown("---")
    # ===================================
    # FOCUS ANALYTICS
    # ===================================

    st.markdown("## 📊 Focus Analytics")

    completed_sessions = 4
    focus_score = min(completed_sessions * 25, 100)

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "🍅 Sessions Today",
            completed_sessions
        )

    with c2:

        st.metric(
            "🔥 Focus Score",
            f"{focus_score}%"
        )

    with c3:

        total_focus = completed_sessions * study_minutes

        st.metric(
            "⏰ Total Focus",
            f"{total_focus} min"
        )

    st.progress(focus_score / 100)

    st.markdown("---")

    # ===================================
    # STUDY STREAK
    # ===================================

    st.markdown("## 🔥 Study Streak")

    streak = min(completed_sessions, 30)

    s1, s2 = st.columns(2)

    with s1:

        st.metric(
            "Current Streak",
            f"{streak} Days"
        )

    with s2:

        xp = completed_sessions * 50

        level = (xp // 250) + 1

        st.metric(
            "⭐ Level",
            level
        )

    st.markdown("---")

    # ===================================
    # DAILY GOAL
    # ===================================

    st.markdown("## 🎯 Daily Goal")

    daily_goal = 5

    completed = completed_sessions

    st.progress(
        min(completed / daily_goal, 1.0)
    )

    st.write(
        f"Completed **{completed}/{daily_goal}** study sessions today."
    )

    st.markdown("---")

    # ===================================
    # HEALTH REMINDERS
    # ===================================

    st.markdown("## 💧 Healthy Study Tips")

    tips = [

        "💧 Drink water after every study session.",

        "👀 Follow the 20-20-20 rule for your eyes.",

        "🚶 Stand up and stretch every hour.",

        "😴 Sleep at least 7–8 hours daily.",

        "🍎 Eat healthy snacks while studying."

    ]

    for tip in tips:

        st.info(tip)

    st.markdown("---")

    # ===================================
    # QUICK ACTIONS
    # ===================================

    st.markdown("## ⚡ Quick Actions")

    a1, a2, a3 = st.columns(3)

    with a1:

        if st.button("📝 Open Tasks"):

            st.info("Go to the Task Manager page.")

    with a2:

        if st.button("🤖 AI Planner"):

            st.info("Go to the AI Planner page.")

    with a3:

        if st.button("🔔 Reminders"):

            st.info("Go to the Reminder Center.")

    st.markdown("---")

    # ===================================
    # DAILY MOTIVATION
    # ===================================

    st.markdown("## 🌟 Daily Motivation")

    quotes = [

        "Stay focused. Every minute counts.",

        "Consistency is the key to success.",

        "Small study sessions create big achievements.",

        "Discipline today, success tomorrow.",

        "Focus on learning, not just finishing."

    ]

    st.success(
        quotes[
            completed_sessions % len(quotes)
        ]
    )

    st.markdown("---")

    # ===================================
    # FOOTER
    # ===================================

    st.markdown(
        """
<div style="
text-align:center;
padding:20px;
color:#9ca3af;
">

🍅 <b>StudyPilot AI Focus Timer</b><br>

Stay Focused • Stay Healthy • Stay Productive

Built with ❤️ using Streamlit

</div>
""",
        unsafe_allow_html=True
    )