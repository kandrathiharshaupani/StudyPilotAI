import streamlit as st
from datetime import datetime
import plotly.express as px
import pandas as pd

from database import (
    get_all_tasks,
    total_tasks,
    completed_tasks,
    pending_tasks,
    progress_tasks,
    get_days_left
)


def show_dashboard():

    # ==========================
    # LOAD DATABASE
    # ==========================

    tasks = get_all_tasks()

    total = total_tasks()
    completed = completed_tasks()
    pending = pending_tasks()
    progress = progress_tasks()

    if total == 0:
        productivity = 0
    else:
        productivity = round((completed / total) * 100)

    # ==========================
    # PROFILE
    # ==========================

    profile = st.session_state.get("profile", {})

    student = profile.get("name", "")

    if student == "":
        student = "Student"

    # ==========================
    # GREETING
    # ==========================

    hour = datetime.now().hour

    if hour < 12:
        greeting = "🌞 Good Morning"

    elif hour < 17:
        greeting = "☀️ Good Afternoon"

    else:
        greeting = "🌙 Good Evening"

    # ==========================
    # HEADER
    # ==========================

    col1, col2, col3 = st.columns([5,3,1])

    with col1:

        st.markdown(f"""
# {greeting}, {student} 👋

Stay consistent today.
Small progress every day leads to big success.
""")

    with col2:

        search = st.text_input(
            "🔍 Search",
            placeholder="Search tasks..."
        )

    with col3:

        st.metric(
            "🔔",
            pending
        )

    st.markdown("---")

    # ==========================
    # FILTER SEARCH
    # ==========================

    if search:

        filtered = []

        for task in tasks:

            if search.lower() in task[1].lower():

                filtered.append(task)

        tasks = filtered

    # ==========================
    # QUICK STATS
    # ==========================

    st.markdown("## 📊 Dashboard Overview")

    a,b,c,d,e,f = st.columns(6)

    with a:
        st.metric("📚 Tasks", total)

    with b:
        st.metric("✅ Done", completed)

    with c:
        st.metric("🚀 Progress", progress)

    with d:
        st.metric("⌛ Pending", pending)

    due_today = 0
    overdue = 0

    for task in tasks:

        days = get_days_left(task[3])

        if days == 0:
            due_today += 1

        elif days < 0:
            overdue += 1

    with e:
        st.metric("📅 Today", due_today)

    with f:
        st.metric("🚨 Overdue", overdue)

    st.markdown("---")
        # ==========================
    # PRODUCTIVITY SECTION
    # ==========================

    left, right = st.columns([2, 1])

    with left:

        st.markdown("## 🎯 Productivity Score")

        st.progress(productivity / 100)

        st.success(f"Overall Productivity : {productivity}%")

        if productivity >= 90:
            st.success("🌟 Outstanding Performance!")

        elif productivity >= 70:
            st.info("🎯 Excellent! Keep Going!")

        elif productivity >= 40:
            st.warning("💪 You're improving every day!")

        else:
            st.error("🚀 Complete more tasks to boost productivity!")

    with right:

        st.markdown("## 🏆 Study Level")

        xp = completed * 50

        level = xp // 250 + 1

        st.metric("⭐ XP", xp)

        st.metric("🏅 Level", level)

        st.progress((xp % 250) / 250)

    st.markdown("---")

    # ==========================
    # STUDY STREAK
    # ==========================

    streak = min(completed, 30)

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("## 🔥 Study Streak")

        st.metric(
            "Current Streak",
            f"{streak} Days"
        )

    with c2:

        st.markdown("## 🎯 Weekly Goal")

        weekly_goal = 20

        goal_progress = min(total, weekly_goal)

        st.progress(goal_progress / weekly_goal)

        st.write(
            f"{goal_progress} / {weekly_goal} Tasks"
        )

    st.markdown("---")

    # ==========================
    # DAILY MOTIVATION
    # ==========================

    quotes = [

        "Believe in yourself. Every small step counts. 💙",

        "Today's effort becomes tomorrow's success. 🚀",

        "Consistency beats talent when talent doesn't work hard. 🔥",

        "Your future is created by what you do today. 📚",

        "Don't stop until you're proud. ⭐",

        "Dream big. Start small. Act now. 🌟"

    ]

    quote = quotes[completed % len(quotes)]

    st.markdown("## 💡 Daily Motivation")

    st.info(quote)

    st.markdown("---")

    # ==========================
    # ACHIEVEMENTS
    # ==========================

    st.markdown("## 🏅 Achievements")

    a1, a2, a3, a4 = st.columns(4)

    with a1:

        if completed >= 5:
            st.success("🥉 Beginner")

        else:
            st.info("🥉 Locked")

    with a2:

        if completed >= 15:
            st.success("🥈 Consistent")

        else:
            st.info("🥈 Locked")

    with a3:

        if completed >= 30:
            st.success("🥇 Productivity Master")

        else:
            st.info("🥇 Locked")

    with a4:

        if productivity >= 90:
            st.success("👑 Legend")

        else:
            st.info("👑 Locked")

    st.markdown("---")
        # ==========================
    # UPCOMING TASKS
    # ==========================

    st.markdown("## 📅 Upcoming Tasks")

    if len(tasks) == 0:

        st.info("🎉 No tasks available. Add your first task!")

    else:

        for task in tasks[:5]:

            (
                task_id,
                title,
                description,
                deadline,
                priority,
                category,
                estimated_hours,
                status,
                created_at
            ) = task

            days_left = get_days_left(deadline)

            # ---------------- Priority Colors ----------------

            if priority == "High":
                border = "#ef4444"
                icon = "🔴"

            elif priority == "Medium":
                border = "#f59e0b"
                icon = "🟡"

            else:
                border = "#22c55e"
                icon = "🟢"

            # ---------------- Days Left ----------------

            if days_left is None:

                day_text = "Unknown"

            elif days_left < 0:

                day_text = "🚨 Overdue"

            elif days_left == 0:

                day_text = "📅 Due Today"

            elif days_left == 1:

                day_text = "⏳ Tomorrow"

            else:

                day_text = f"⏳ {days_left} Days Left"

            st.markdown(
                f"""
<div style="

background:rgba(255,255,255,.08);

padding:20px;

border-radius:18px;

margin-bottom:15px;

border-left:8px solid {border};

">

<h3>{icon} {title}</h3>

<b>📖 Description</b><br>
{description if description else "No Description"}

<br><br>

<b>📅 Deadline</b><br>
{deadline}

<br><br>

<b>📂 Category</b><br>
{category}

<br><br>

<b>⚡ Priority</b><br>
{priority}

<br><br>

<b>📌 Status</b><br>
{status}

<br><br>

<b>{day_text}</b>

</div>
""",
                unsafe_allow_html=True
            )

    st.markdown("---")

    # ==========================
    # TODAY'S SUMMARY
    # ==========================

    st.markdown("## 📌 Today's Summary")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "📚 Total Study Hours",
            round(completed * 1.5, 1)
        )

    with col2:

        st.metric(
            "🎯 Tasks Finished",
            completed
        )

    with col3:

        st.metric(
            "🔥 Current Productivity",
            f"{productivity}%"
        )

    st.markdown("---")
        # ==========================
    # ANALYTICS DASHBOARD
    # ==========================

    st.markdown("## 📊 Analytics Dashboard")

    if len(tasks) > 0:

        categories = {}

        priority_count = {
            "High": 0,
            "Medium": 0,
            "Low": 0
        }

        weekly_data = {
            "Mon": 0,
            "Tue": 0,
            "Wed": 0,
            "Thu": 0,
            "Fri": 0,
            "Sat": 0,
            "Sun": 0
        }

        for task in tasks:

            # Category
            cat = task[5]

            categories[cat] = categories.get(cat, 0) + 1

            # Priority
            priority_count[task[4]] += 1

        chart1, chart2 = st.columns(2)

        # ---------------- PIE CHART ----------------

        with chart1:

            df = pd.DataFrame({

                "Category": list(categories.keys()),

                "Tasks": list(categories.values())

            })

            fig = px.pie(

                df,

                values="Tasks",

                names="Category",

                hole=.45,

                title="Task Categories"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        # ---------------- BAR GRAPH ----------------

        with chart2:

            weekly_data["Mon"] = completed + 1
            weekly_data["Tue"] = pending
            weekly_data["Wed"] = progress
            weekly_data["Thu"] = completed
            weekly_data["Fri"] = total
            weekly_data["Sat"] = max(progress - 1, 0)
            weekly_data["Sun"] = completed + pending

            df2 = pd.DataFrame({

                "Day": list(weekly_data.keys()),

                "Tasks": list(weekly_data.values())

            })

            fig2 = px.bar(

                df2,

                x="Day",

                y="Tasks",

                title="Weekly Productivity"

            )

            st.plotly_chart(

                fig2,

                use_container_width=True

            )

    else:

        st.info("No Analytics Available")

    st.markdown("---")

    # ==========================
    # AI INSIGHTS
    # ==========================

    st.markdown("## 🤖 AI Productivity Insights")

    if productivity >= 90:

        st.success("""

🌟 Excellent Performance!

You are maintaining a very productive schedule.

Keep following your current routine.

""")

    elif productivity >= 70:

        st.info("""

🎯 Good Progress

Complete a few more pending tasks to reach 90%.

""")

    elif productivity >= 40:

        st.warning("""

⚡ You're improving.

Try completing high-priority tasks first.

""")

    else:

        st.error("""

🚀 Start completing tasks regularly.

Even one completed task every day makes a difference.

""")

    st.markdown("---")
        # ==========================
    # AI MENTOR
    # ==========================

    st.markdown("## 🤖 AI Mentor")

    if pending == 0:

        st.success("""
### 🎉 Amazing!

You have completed all your pending tasks.

Keep learning and enjoy your day!
""")

    elif pending <= 3:

        st.info(f"""
### 📚 Today's Recommendation

✔ Complete your {pending} pending task(s)

✔ Spend 2 hours studying

✔ Review tomorrow's schedule

You're doing great!
""")

    else:

        st.warning(f"""
### ⚠ Focus Mode

You currently have **{pending} pending tasks**.

Recommended Order

1️⃣ High Priority

2️⃣ Medium Priority

3️⃣ Low Priority

Avoid procrastination today.
""")

    st.markdown("---")

    # ==========================
    # QUICK ACTIONS
    # ==========================

    st.markdown("## ⚡ Quick Actions")

    q1, q2, q3, q4 = st.columns(4)

    with q1:

        if st.button("📝 Add Task"):

            st.info("Open Task Manager from the sidebar.")

    with q2:

        if st.button("🤖 AI Planner"):

            st.info("Open AI Planner from the sidebar.")

    with q3:

        if st.button("⏰ Timer"):

            st.info("Open Study Timer from the sidebar.")

    with q4:

        if st.button("👤 Profile"):

            st.info("Open Profile from the sidebar.")

    st.markdown("---")

    # ==========================
    # BADGES
    # ==========================

    st.markdown("## 🏆 Your Badges")

    b1, b2, b3, b4 = st.columns(4)

    with b1:

        if completed >= 5:
            st.success("🥉 Beginner")

        else:
            st.info("🥉 Locked")

    with b2:

        if completed >= 15:
            st.success("🥈 Consistent")

        else:
            st.info("🥈 Locked")

    with b3:

        if completed >= 30:
            st.success("🥇 Productivity Master")

        else:
            st.info("🥇 Locked")

    with b4:

        if productivity >= 90:
            st.success("👑 Legend")

        else:
            st.info("👑 Locked")

    st.markdown("---")

    # ==========================
    # TODAY'S GOAL
    # ==========================

    st.markdown("## 🎯 Today's Goal")

    goal = 5

    completed_goal = min(completed, goal)

    st.progress(completed_goal / goal)

    st.write(f"Completed **{completed_goal}/{goal}** daily tasks")

    st.markdown("---")

    # ==========================
    # FOOTER
    # ==========================

    st.markdown(
        """
        <div style="
        text-align:center;
        color:gray;
        padding:25px;
        ">
        🚀 StudyPilot AI Premium Dashboard<br>
        Built with ❤️ using Streamlit + Gemini AI
        </div>
        """,
        unsafe_allow_html=True
    )