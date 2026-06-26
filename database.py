import sqlite3
from datetime import datetime, date, timedelta

DB_NAME = "studypilot.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    return sqlite3.connect(
        DB_NAME,
        check_same_thread=False
    )


# ==========================================
# INITIALIZE DATABASE
# ==========================================

def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS tasks(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        title TEXT NOT NULL,

        description TEXT,

        deadline TEXT,

        priority TEXT,

        category TEXT,

        estimated_hours REAL,

        status TEXT DEFAULT 'Pending',

        created_at TEXT

    )

    """)

    conn.commit()

    conn.close()


# ==========================================
# ADD TASK
# ==========================================

def add_task(

    title,

    description,

    deadline,

    priority,

    category,

    estimated_hours,

    status="Pending"

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO tasks(

        title,

        description,

        deadline,

        priority,

        category,

        estimated_hours,

        status,

        created_at

    )

    VALUES(?,?,?,?,?,?,?,?)

    """,

    (

        title,

        description,

        deadline,

        priority,

        category,

        estimated_hours,

        status,

        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    )

    )

    conn.commit()

    conn.close()


# ==========================================
# GET ALL TASKS
# ==========================================

def get_all_tasks():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM tasks

    ORDER BY deadline ASC

    """)

    tasks = cursor.fetchall()

    conn.close()

    return tasks
# ==========================================
# UPDATE TASK STATUS
# ==========================================

def update_task_status(task_id, status):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        "UPDATE tasks SET status=? WHERE id=?",

        (status, task_id)

    )

    conn.commit()

    conn.close()


# ==========================================
# UPDATE TASK
# ==========================================

def update_task(

    task_id,

    title,

    description,

    deadline,

    priority,

    category,

    estimated_hours,

    status

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

    UPDATE tasks

    SET

        title=?,

        description=?,

        deadline=?,

        priority=?,

        category=?,

        estimated_hours=?,

        status=?

    WHERE id=?

    """,

    (

        title,

        description,

        deadline,

        priority,

        category,

        estimated_hours,

        status,

        task_id

    )

    )

    conn.commit()

    conn.close()


# ==========================================
# DELETE TASK
# ==========================================

def delete_task(task_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        "DELETE FROM tasks WHERE id=?",

        (task_id,)

    )

    conn.commit()

    conn.close()


# ==========================================
# DASHBOARD STATISTICS
# ==========================================

def total_tasks():

    return len(get_all_tasks())


def completed_tasks():

    return len(

        [

            task for task in get_all_tasks()

            if task[7] == "Completed"

        ]

    )


def pending_tasks():

    return len(

        [

            task for task in get_all_tasks()

            if task[7] == "Pending"

        ]

    )


def progress_tasks():

    return len(

        [

            task for task in get_all_tasks()

            if task[7] == "In Progress"

        ]

    )


# ==========================================
# PRODUCTIVITY
# ==========================================

def productivity_percentage():

    total = total_tasks()

    if total == 0:

        return 0

    completed = completed_tasks()

    return int(

        (completed / total) * 100

    )
# ==========================================
# DAYS LEFT
# ==========================================

def get_days_left(deadline):

    try:

        deadline_date = datetime.strptime(
            deadline,
            "%Y-%m-%d"
        ).date()

        return (deadline_date - date.today()).days

    except Exception:

        return None


# ==========================================
# TASKS DUE TODAY
# ==========================================

def get_tasks_due_today():

    today = date.today().strftime("%Y-%m-%d")

    return [

        task

        for task in get_all_tasks()

        if task[3] == today and task[7] != "Completed"

    ]


# ==========================================
# TASKS DUE SOON
# ==========================================

def get_tasks_due_soon(days=3):

    today = date.today()

    end_day = today + timedelta(days=days)

    result = []

    for task in get_all_tasks():

        try:

            deadline = datetime.strptime(

                task[3],

                "%Y-%m-%d"

            ).date()

            if today <= deadline <= end_day:

                if task[7] != "Completed":

                    result.append(task)

        except Exception:

            pass

    return result


# ==========================================
# OVERDUE TASKS
# ==========================================

def get_overdue_tasks():

    today = date.today()

    result = []

    for task in get_all_tasks():

        try:

            deadline = datetime.strptime(

                task[3],

                "%Y-%m-%d"

            ).date()

            if deadline < today:

                if task[7] != "Completed":

                    result.append(task)

        except Exception:

            pass

    return result


# ==========================================
# COMPLETED TASKS
# ==========================================

def get_completed_tasks():

    return [

        task

        for task in get_all_tasks()

        if task[7] == "Completed"

    ]


# ==========================================
# HIGH PRIORITY TASKS
# ==========================================

def get_high_priority_tasks():

    return [

        task

        for task in get_all_tasks()

        if task[4] == "High"

        and task[7] != "Completed"

    ]


# ==========================================
# TODAY'S PRODUCTIVITY
# ==========================================

def get_today_productivity():

    total = total_tasks()

    completed = completed_tasks()

    if total == 0:

        return 0

    return round((completed / total) * 100)


# ==========================================
# DATABASE STARTUP
# ==========================================

init_db()