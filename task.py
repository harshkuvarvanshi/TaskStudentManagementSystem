from datetime import datetime
 
def add_task(tasks):
    title = input("Enter title: ")
    description = input("Enter description: ")
    priority = input("Priority (low/medium/high): ").lower()
 
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "priority": priority,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
 
    tasks.append(task)
    print("Task added")
 
def view_tasks(tasks):
    for task in tasks:
        print(task)