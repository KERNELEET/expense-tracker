import json

def addtask():
    task = input("Enter the task you want to enter (or 0 to cancel): ").strip()
    if task == "0":
        return
    if task == "":
        print("Invalid string. Please try again.")
        return addtask()
    try:
        with open("track.txt", "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        tasks = []

    tasks.append(task)

    with open("track.txt", "w") as file:
        json.dump(tasks, file, indent=2)

    print(f"Task '{task}' added successfully")
