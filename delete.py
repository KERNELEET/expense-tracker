import json
from view import viewtask
def deletetask():
    viewtask()
    choice = int(input("Enter the number you wanna delete"))
    if (choice<=0):
        print("Please Enter Valid Number")
    else:            
     with open("track.txt","r") as file:
        tasks = json.load(file)
        count = len(tasks)
     tasks.pop(choice-1)
     with open("track.txt","w") as file:
        json.dump(tasks,file,indent=2)
        print("Task deleted successfully")