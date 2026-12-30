import json
def load_tasks():
    try:
        with open("todo.json") as f:
            l=json.load(f)
    except FileNotFoundError:
        l=[]
    except json.JSONDecodeError:
        l=[]
    return l
def save_tasks(tasks):
    with open("todo.json","w") as f:
        json.dump(tasks,f,indent=2)
def add_task(tasks,text):
    tasks.append({"task":text,"done":False})
def show_tasks(tasks):
    if tasks==[]:
        print("No tasks yet")
    else:
        for i,task in enumerate(tasks,1):
            if task["done"]==True:
                print(f"{i}. [x] {task["task"]}")
            else:
                print(f"{i}. [ ] {task["task"]}")
def complete_task(tasks,number):
    if(number>=1 and number<=len(tasks)):
        tasks[number-1]["done"]=True
        print("Marked done:",tasks[number-1]["task"])
    else:
        print("Invalid number")
def delete_task(tasks,number):
    if(number>=1 and number<=len(tasks)):
        print("Deleted:",tasks[number-1]["task"])
        del tasks[number-1]
    else:
        print("Invalid number")
def main():
    tasks = load_tasks()
    while True:
        print("1. Show tasks")
        print("2. Add task")
        print("3. Mark task done")
        print("4. Delete task")
        print("5. Quit")
        choice = input("Choose: ")
        if choice == "5":
            break
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            text = input("Task: ")
            add_task(tasks, text)
            save_tasks(tasks)
        elif choice == "5":
            break
        elif choice == "3":
            try:
                number = int(input("Number: "))
                complete_task(tasks, number)
                save_tasks(tasks)
            except ValueError:
                print("Please enter a number")
        elif choice == "4":
            try:
                number = int(input("Number: "))
                delete_task(tasks, number)
                save_tasks(tasks)
            except ValueError:
                print("Please enter a number")
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()     
        



        



