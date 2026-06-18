tasks = []

while True:
    print("your personal to do list")
    print("1.add new task")
    print("2.view tasks")
    print("3.exit")
    choice = input("enter your choice: ")
    if choice == "1":
        task = input("enter the task to add: ")
        tasks.append(task)
        print("Saved!")
    elif choice == "2":
        print(tasks)
    elif choice == "3":
        print("goodbye!")
        break
    else:
        print("invailed choice, please try again!")
