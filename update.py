import json
def updatetask():
    with open("track.txt","r") as file:
        tasks = json.load(file)
        count = len(tasks)
    try:
        choice = int(input("Enter task number to update:"))
        if choice < 1 or choice > count:
            print("Invalid Choice")
            return
    except ValueError:
        print("Please enter a number")
        return
    
    new_task = input("Enter new task name").strip()
    if not new_task:
        print("Task cannot be empty")
        return
    tasks[choice-1] = new_task

    with open("track.txt","w") as file:
        json.dump(tasks,file,indent=2)
    print("Task updated successfully")
