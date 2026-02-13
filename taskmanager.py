import os
import csv
import json

#File to store tasks
File_Name="tasks.txt"

#load tasks from a file
def load_tasks():
    tasks={}
    if os.path.exists(File_Name):
        with open(File_Name,"r") as file:
            for line in file:
                task_id,title,status,priorityy=line.strip().split("|")
                tasks[int(task_id)]={"title":title,"status":status,"priority":priorityy}
    return tasks

# Save tasks to file

def save_tasks(tasks):
    with open(File_Name,"w") as file:
        for task_id,task in tasks.items():
            file.write(f"{task_id}|{task['title']}|{task['status']}|{task['priority']}\n")
            
#Add a new task

def add_task(tasks):
    title=input("Enter task title:")
    priorityy=input("Enter priority for task")
    task_id=max(tasks.keys(),default=0)+1
    tasks[task_id]={"title":title,"status":"incomplete","priority":priorityy}
    print(f"Task '{title}' & priority as {priorityy}added.")
    
#view all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available")
    else:
        for task_id,task in tasks.items():
            print(f"[{task_id}] {task['title']}-{task['status']}-{task['priority']}")

#Mark task as complete

def mark_task_complete(tasks):
    task_id=int(input("Enter task Id to mark as complete:"))
    if task_id in tasks:
        tasks[task_id]["status"]="complete"
        print(f"Task'{tasks[task_id]['title']}' marked as complete")
    else:
        print("Task id not found")
        
#Delete task 

def delete_task(tasks):
    task_id=int(input("Enter task Id to delete:"))
    if task_id in tasks:
        deleted_task=tasks.pop(task_id)
        print(f"Task'{deleted_task['title']}' deleted")
    else:
        print("Task id not found")

# export to csv

def exp_json(tasks):
    with open("tasks.json","w") as file:
        json.dump(tasks,file,indent=4)
    print("tasks exported successfully")

def exp_csv(tasks):
    with open("tasks.csv","w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(["task_id","Title","Status","Prirority"])
        for taskid,tasks in tasks.items():
            writer.writerow([taskid,tasks['title'],tasks['status'],tasks['priority']])
    print("Tasks added to csv")
        
    
        
    
#Main menu
def main():
    tasks=load_tasks()
    while True:
        print("\n Task Manager Menu:")
        print("1.Add Task")
        print("2.View Tasks")
        print("3.Mark Task as Complete")
        print("4.Delete task")
        print("5.export to json")
        print("6.export to csv")
        print("7.Exit")
        choice=input("Enter your choice")
        
        if choice=="1":
            add_task(tasks)
        elif choice=="2":
            view_tasks(tasks)
        elif choice=="3":
            mark_task_complete(tasks)
        elif choice=="4":
            delete_task(tasks)
        elif choice=="5":
            exp_json(tasks)
        elif choice=="6":
            exp_csv(tasks)
        elif choice=="7":
            save_tasks(tasks)
            print("goodn bur")
            break
        else:
            print("Invalid choice")
            
if __name__=="__main__":
    main()
        
        
        
    
    
    

    
    
        
         
    
            
                 