from utils import db, log_activity
from datetime import datetime

tasks_col = db["tasks"]

@log_activity
def add_task(task, deadline):
    t = {"task": task, "deadline": deadline, "status": "pending"}
    tasks_col.insert_one(t)
    print(" Task added!")

@log_activity
def view_tasks():
    for task in tasks_col.find():
        print(f"- {task['task']} (Due: {task['deadline']}, Status: {task['status']})")

@log_activity
def check_reminders():
    now = datetime.now().strftime("%Y-%m-%d")
    for task in tasks_col.find({"deadline": now, "status": "pending"}):
        print(f"Reminder: {task['task']} is due today!")
