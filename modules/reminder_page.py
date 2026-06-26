import streamlit as st
from datetime import datetime

from database import (
    get_all_tasks,
    get_days_left
)


def show_reminders():

    st.markdown("""
    <div class='main-title'>
        🔔 Smart Reminder Center
    </div>

    <div class='sub-title'>
        Stay updated with your assignments,
        exams and project deadlines.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    tasks = get_all_tasks()

    today_tasks = []
    upcoming_tasks = []
    overdue_tasks = []

    for task in tasks:

        deadline = task[3]

        days = get_days_left(deadline)

        if days is None:
            continue

        if days < 0:

            overdue_tasks.append(task)

        elif days == 0:

            today_tasks.append(task)

        elif days <= 3:

            upcoming_tasks.append(task)

    total = len(tasks)

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "📚 Total Tasks",
            total
        )

    with c2:

        st.metric(
            "📅 Due Today",
            len(today_tasks)
        )

    with c3:

        st.metric(
            "⏳ Upcoming",
            len(upcoming_tasks)
        )

    with c4:

        st.metric(
            "🚨 Overdue",
            len(overdue_tasks)
        )

    st.markdown("---")

    # ===================================
    # TODAY
    # ===================================

    st.markdown("## 📅 Due Today")

    if len(today_tasks) == 0:

        st.success(
            "🎉 No tasks due today."
        )

    else:

        for task in today_tasks:

            st.warning(
                f"""
### {task[1]}

Priority : {task[4]}

Category : {task[5]}

Deadline : {task[3]}
"""
            )

    st.markdown("---")

    # ===================================
    # UPCOMING
    # ===================================

    st.markdown("## ⏳ Upcoming Deadlines")
    # ===================================
    # UPCOMING TASKS
    # ===================================

    if len(upcoming_tasks) == 0:

        st.success("🎉 No upcoming deadlines.")

    else:

        for task in upcoming_tasks:

            days = get_days_left(task[3])

            if task[4] == "High":

                color = "#ef4444"
                icon = "🔴"

            elif task[4] == "Medium":

                color = "#f59e0b"
                icon = "🟡"

            else:

                color = "#22c55e"
                icon = "🟢"

            st.markdown(
                f"""
<div class="task-card">

<h3>{icon} {task[1]}</h3>

<p><b>📂 Category:</b> {task[5]}</p>

<p><b>⭐ Priority:</b>
<span style="color:{color};font-weight:bold;">
{task[4]}
</span>
</p>

<p><b>📅 Deadline:</b> {task[3]}</p>

<p><b>⏳ Remaining:</b> {days} day(s)</p>

</div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("---")

    # ===================================
    # OVERDUE TASKS
    # ===================================

    st.markdown("## 🚨 Overdue Tasks")

    if len(overdue_tasks) == 0:

        st.success("🎉 No overdue tasks.")

    else:

        for task in overdue_tasks:

            st.error(
                f"""
🚨 **{task[1]}**

Priority : {task[4]}

Category : {task[5]}

Deadline : {task[3]}

Please complete this task as soon as possible.
"""
            )

    st.markdown("---")

    # ===================================
    # HIGH PRIORITY TASKS
    # ===================================

    st.markdown("## 🔥 High Priority Tasks")

    high_priority = [

        task for task in tasks

        if task[4] == "High"

        and task[7] != "Completed"

    ]

    if len(high_priority) == 0:

        st.success("🎉 No high priority tasks remaining.")

    else:

        for task in high_priority:

            st.warning(
                f"""
🔴 **{task[1]}**

Deadline : {task[3]}

Status : {task[7]}
"""
            )

    st.markdown("---")

    # ===================================
    # DAILY SUMMARY
    # ===================================

    st.markdown("## 📋 Reminder Summary")

    st.info(
        f"""
📚 Total Tasks : {total}

📅 Due Today : {len(today_tasks)}

⏳ Upcoming : {len(upcoming_tasks)}

🚨 Overdue : {len(overdue_tasks)}

🔥 High Priority : {len(high_priority)}
"""
    )

    st.markdown("---")
    # ===================================
    # PRODUCTIVITY SCORE
    # ===================================

    st.markdown("## 📊 Productivity Score")

    completed_tasks = len(

        [

            task for task in tasks

            if task[7] == "Completed"

        ]

    )

    if total == 0:

        productivity = 0

    else:

        productivity = int(

            (completed_tasks / total) * 100

        )

    c1, c2 = st.columns(2)

    with c1:

        st.metric(

            "🚀 Productivity",

            f"{productivity}%"

        )

        st.progress(productivity / 100)

    with c2:

        st.metric(

            "✅ Completed",

            completed_tasks

        )

        st.metric(

            "📌 Pending",

            total - completed_tasks

        )

    st.markdown("---")

    # ===================================
    # DAILY CHECKLIST
    # ===================================

    st.markdown("## ✅ Daily Checklist")

    checklist = [

        "📚 Revise today's topics",

        "📝 Complete assignments",

        "📖 Read notes",

        "💧 Drink enough water",

        "😴 Sleep at least 7 hours"

    ]

    for item in checklist:

        st.checkbox(item)

    st.markdown("---")

    # ===================================
    # QUICK ACTIONS
    # ===================================

    st.markdown("## ⚡ Quick Actions")

    a1, a2, a3 = st.columns(3)

    with a1:

        if st.button("📝 Task Manager"):

            st.info("Open Task Manager from the sidebar.")

    with a2:

        if st.button("🤖 AI Planner"):

            st.info("Open AI Planner from the sidebar.")

    with a3:

        if st.button("⏰ Study Timer"):

            st.info("Open Timer from the sidebar.")

    st.markdown("---")

    # ===================================
    # MOTIVATION
    # ===================================

    st.markdown("## 🌟 Daily Motivation")

    quotes = [

        "Small progress every day leads to big success.",

        "Consistency beats perfection.",

        "One completed task is better than ten planned tasks.",

        "Focus on progress, not pressure.",

        "Study today for a brighter tomorrow."

    ]

    quote = quotes[

        completed_tasks % len(quotes)

    ]

    st.success(quote)

    st.markdown("---")

    # ===================================
    # FOOTER
    # ===================================

    st.markdown(

        """
<div style="

text-align:center;

padding:20px;

color:gray;

">

🔔 StudyPilot AI Reminder Center

Stay Organized • Stay Focused • Stay Ahead

Built with ❤️ using Streamlit

</div>

""",

        unsafe_allow_html=True

    )