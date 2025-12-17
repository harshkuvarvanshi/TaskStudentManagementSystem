def sort_tasks(tasks, sort_by):
    if sort_by == "priority":
        tasks.sort(key=lambda x: x["priority"])
    elif sort_by == "status":
        tasks.sort(key=lambda x: x["completed"])