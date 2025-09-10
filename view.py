import json

def viewtask():
    try:
        with open("track.txt", "r") as file:
            content = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No Data Found To Be Read")
        return

    if not content:
        print("No Data Found To Be Read")
        return

    content = [str(t).strip() for t in content]
    for i, task in enumerate(content, start=1):
        print(f"{i}. {task}")
