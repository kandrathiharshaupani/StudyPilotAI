import streamlit as st
import pandas as pd
from datetime import datetime
import os

from database import (
    add_task,
    get_all_tasks,
    update_task_status,
    delete_task,
    get_days_left
)


def show_task_manager():

    st.markdown("""
    <div class='main-title'>
        📝 Smart Task Manager
    </div>

    <div class='sub-title'>
        Organize your assignments, projects, exams and personal tasks efficiently.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # =====================================
    # SEARCH & FILTER
    # =====================================

    c1, c2, c3 = st.columns([3,2,2])

    with c1:

        search = st.text_input(
            "🔍 Search Tasks",
            placeholder="Search by title..."
        )

    with c2:

        priority_filter = st.selectbox(

            "Priority",

            [

                "All",

                "High",

                "Medium",

                "Low"

            ]

        )

    with c3:

        category_filter = st.selectbox(

            "Category",

            [

                "All",

                "Assignment",

                "Project",

                "Exam",

                "Study",

                "Hackathon",

                "Personal"

            ]

        )

    st.markdown("---")

    # =====================================
    # ADD TASK
    # =====================================

    st.markdown("## ➕ Add New Task")

    with st.form("task_form"):

        title = st.text_input(
            "Task Title"
        )

        description = st.text_area(
            "Description"
        )

        col1, col2 = st.columns(2)

        with col1:

            deadline = st.date_input(
                "Deadline"
            )

            priority = st.selectbox(

                "Priority",

                [

                    "High",

                    "Medium",

                    "Low"

                ]

            )

        with col2:

            category = st.selectbox(

                "Category",

                [

                    "Assignment",

                    "Project",

                    "Exam",

                    "Study",

                    "Hackathon",

                    "Personal"

                ]

            )

            estimated_hours = st.number_input(

                "Estimated Hours",

                min_value=1,

                max_value=100,

                value=2

            )

        uploaded_file = st.file_uploader(

            "📎 Attach Notes (Optional)",

            type=[

                "pdf",

                "png",

                "jpg",

                "jpeg",

                "docx"

            ]

        )
        submitted = st.form_submit_button("🚀 Add Task")

        if submitted:

            if title.strip() == "":

                st.error("Please enter a task title.")

            else:

                attachment_path = ""

                if uploaded_file is not None:

                    os.makedirs("uploads", exist_ok=True)

                    attachment_path = os.path.join(
                        "uploads",
                        uploaded_file.name
                    )

                    with open(attachment_path, "wb") as f:

                        f.write(uploaded_file.getbuffer())

                # ---------------- AI Priority Suggestion ----------------

                ai_priority = priority

                if estimated_hours >= 8:

                    ai_priority = "High"

                elif estimated_hours >= 4:

                    ai_priority = "Medium"

                else:

                    ai_priority = priority

                add_task(

                    title,

                    description,

                    str(deadline),

                    ai_priority,

                    category,

                    estimated_hours

                )

                st.success("✅ Task Added Successfully!")

                st.balloons()

                st.rerun()

    st.markdown("---")

    # =====================================
    # TASK STATISTICS
    # =====================================

    tasks = get_all_tasks()

    total_tasks = len(tasks)

    completed_tasks = len(

        [

            t for t in tasks

            if t[7] == "Completed"

        ]

    )

    pending_tasks = len(

        [

            t for t in tasks

            if t[7] == "Pending"

        ]

    )

    progress_tasks = len(

        [

            t for t in tasks

            if t[7] == "In Progress"

        ]

    )

    s1, s2, s3, s4 = st.columns(4)

    with s1:

        st.metric(

            "📚 Total",

            total_tasks

        )

    with s2:

        st.metric(

            "✅ Completed",

            completed_tasks

        )

    with s3:

        st.metric(

            "🚀 Progress",

            progress_tasks

        )

    with s4:

        st.metric(

            "⌛ Pending",

            pending_tasks

        )

    st.markdown("---")

    # =====================================
    # TASK LIST
    # =====================================

    st.markdown("## 📋 Your Tasks")        
    if total_tasks == 0:

        st.info("🎉 No tasks available. Add your first task!")

    else:

        for task in tasks:

            task_id = task[0]
            title = task[1]
            description = task[2]
            deadline = task[3]
            priority = task[4]
            category = task[5]
            estimated_hours = task[6]
            status = task[7]

            # ---------------- SEARCH ----------------

            if search:

                if search.lower() not in title.lower():
                    continue

            # ---------------- FILTER ----------------

            if priority_filter != "All":

                if priority != priority_filter:
                    continue

            if category_filter != "All":

                if category != category_filter:
                    continue

            # ---------------- COLORS ----------------

            if priority == "High":

                color = "#ef4444"
                icon = "🔴"

            elif priority == "Medium":

                color = "#f59e0b"
                icon = "🟡"

            else:

                color = "#22c55e"
                icon = "🟢"

            # ---------------- DAYS LEFT ----------------

            days = get_days_left(deadline)

            if days is None:

                day_text = "Unknown"

            elif days < 0:

                day_text = "🚨 Overdue"

            elif days == 0:

                day_text = "📅 Due Today"

            elif days == 1:

                day_text = "⏳ Tomorrow"

            else:

                day_text = f"⏳ {days} Days Left"

            st.markdown(
                f"""
<div class="task-card">

<h3>{icon} {title}</h3>

<p><b>Description:</b><br>{description}</p>

<p><b>Category:</b> {category}</p>

<p><b>Priority:</b>
<span style="color:{color};font-weight:bold;">
{priority}
</span>
</p>

<p><b>Deadline:</b> {deadline}</p>

<p><b>Estimated Hours:</b> {estimated_hours}</p>

<p><b>Status:</b> {status}</p>

<p><b>{day_text}</b></p>

</div>
""",
                unsafe_allow_html=True
            )

            b1, b2, b3 = st.columns(3)

            with b1:

                if st.button(
                    "✅ Complete",
                    key=f"complete_{task_id}"
                ):

                    update_task_status(
                        task_id,
                        "Completed"
                    )

                    st.rerun()

            with b2:

                if st.button(
                    "🚀 In Progress",
                    key=f"progress_{task_id}"
                ):

                    update_task_status(
                        task_id,
                        "In Progress"
                    )

                    st.rerun()

            with b3:

                if st.button(
                    "🗑 Delete",
                    key=f"delete_{task_id}"
                ):

                    delete_task(task_id)

                    st.success("Task Deleted")

                    st.rerun()

            st.markdown("---")
    # =====================================
    # PRODUCTIVITY ANALYTICS
    # =====================================

    st.markdown("## 📊 Task Analytics")

    left, right = st.columns(2)

    with left:

        if total_tasks > 0:

            completion = int((completed_tasks / total_tasks) * 100)

        else:

            completion = 0

        st.progress(completion / 100)

        st.success(
            f"Completion Rate : {completion}%"
        )

    with right:

        st.metric(
            "⭐ Productivity Score",
            completion
        )

    st.markdown("---")

    # =====================================
    # AI TASK SUGGESTIONS
    # =====================================

    st.markdown("## 🤖 AI Suggestions")

    if pending_tasks == 0:

        st.success("""
🎉 Amazing!

You have completed all pending tasks.

Take a break or start learning something new.
""")

    elif pending_tasks <= 3:

        st.info("""
📚 Recommended

• Finish High Priority Tasks

• Revise Today's Topics

• Plan Tomorrow
""")

    else:

        st.warning("""
⚠ Heavy Workload

Suggested Order

1️⃣ High Priority

2️⃣ Medium Priority

3️⃣ Low Priority

Avoid multitasking.
""")

    st.markdown("---")

    # =====================================
    # EXPORT
    # =====================================

    st.markdown("## 📤 Export")

    export_df = pd.DataFrame(

        tasks,

        columns=[

            "ID",

            "Title",

            "Description",

            "Deadline",

            "Priority",

            "Category",

            "Estimated Hours",

            "Status",

            "Created"

        ]

    )

    csv = export_df.to_csv(index=False)

    st.download_button(

        "📄 Export CSV",

        csv,

        "StudyPilotTasks.csv",

        "text/csv"

    )

    st.markdown("---")

    # =====================================
    # FAVORITES (Future)
    # =====================================

    st.markdown("## ⭐ Favorite Tasks")

    st.info(
        "This feature will allow students to pin important tasks."
    )

    st.markdown("---")

    # =====================================
    # ATTACHMENTS
    # =====================================

    st.markdown("## 📎 Attachments")

    st.info(
        "Uploaded PDFs, Images and Documents will appear here."
    )

    st.markdown("---")
    # =====================================
    # STUDY STREAK
    # =====================================

    st.markdown("## 🔥 Study Streak")

    streak = min(completed_tasks, 30)

    c1, c2 = st.columns(2)

    with c1:

        st.metric(
            "Current Streak",
            f"{streak} Days"
        )

    with c2:

        xp = completed_tasks * 50

        level = (xp // 250) + 1

        st.metric(
            "⭐ Level",
            level
        )

        st.metric(
            "💎 XP",
            xp
        )

    st.markdown("---")

    # =====================================
    # BADGES
    # =====================================

    st.markdown("## 🏆 Achievement Badges")

    b1, b2, b3, b4 = st.columns(4)

    with b1:

        if completed_tasks >= 5:
            st.success("🥉 Beginner")
        else:
            st.info("🥉 Locked")

    with b2:

        if completed_tasks >= 15:
            st.success("🥈 Consistent")
        else:
            st.info("🥈 Locked")

    with b3:

        if completed_tasks >= 30:
            st.success("🥇 Productivity Master")
        else:
            st.info("🥇 Locked")

    with b4:

        if completion >= 90:
            st.success("👑 Legend")
        else:
            st.info("👑 Locked")

    st.markdown("---")

    # =====================================
    # DAILY GOAL
    # =====================================

    st.markdown("## 🎯 Daily Goal")

    daily_goal = 5

    goal_progress = min(completed_tasks, daily_goal)

    st.progress(goal_progress / daily_goal)

    st.write(
        f"Completed **{goal_progress}/{daily_goal}** tasks today."
    )

    st.markdown("---")

    # =====================================
    # QUICK ACTIONS
    # =====================================

    st.markdown("## ⚡ Quick Actions")

    q1, q2, q3, q4 = st.columns(4)

    with q1:

        if st.button("➕ New Task"):

            st.info("Use the Add Task form above.")

    with q2:

        if st.button("🤖 AI Planner"):

            st.info("Open AI Planner from the sidebar.")

    with q3:

        if st.button("⏰ Study Timer"):

            st.info("Open the Timer page.")

    with q4:

        if st.button("👤 Profile"):

            st.info("Open your Profile page.")

    st.markdown("---")

    # =====================================
    # AI MENTOR
    # =====================================

    st.markdown("## 🤖 AI Mentor")

    if completion >= 90:

        st.success("""
🌟 Fantastic!

You're maintaining excellent productivity.

Keep up your routine and remember to take healthy breaks.
""")

    elif completion >= 70:

        st.info("""
📚 Great Work!

You're close to completing everything.

Focus on your remaining high-priority tasks.
""")

    elif completion >= 40:

        st.warning("""
⚡ You're making progress.

Finish one more task today to improve your productivity.
""")

    else:

        st.error("""
🚀 Let's get started!

Choose one small task and complete it.

Small wins create big success.
""")

    st.markdown("---")

    # =====================================
    # FOOTER
    # =====================================

    st.markdown(
        """
<div style="
text-align:center;
padding:25px;
color:#9ca3af;
">

🎓 StudyPilot AI Premium Task Manager

Built with ❤️ using Streamlit + Gemini AI

</div>
""",
        unsafe_allow_html=True
    )                