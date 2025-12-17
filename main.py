from storage import load_data, save_data
from task import add_task, view_tasks
 
def main():
    data = load_data()
    username = input("Enter username: ")
 
    if username not in data:
        data[username] = []
 
    tasks = data[username]
 
    while True:
        print("1 Add Task")
        print("2 View Tasks")
        print("3 Exit")
 
        choice = input("Choose: ")
 
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            save_data(data)
            break
 
main()