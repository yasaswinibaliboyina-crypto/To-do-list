task=[]
while True:
    print("\n------TO- DO-LIST----")
    print("1.Add task")
    print("2.Remove task")
    print("3.View task")
    print("4.Exit")

    choice=input("Enter a choice:")

    if(choice=="1"):
       add=input("Enter Task:")
       task.append(add)
       print("Added successfully!")

    elif(choice=="2"):
        popoff=input("Enter task to be removed:")
        if popoff in task:
            task.remove(popoff)
            print("Task removed!")
        else:
            print("Task not found.")

    elif(choice=="3"):
        for i in task:
            print(i)

    elif choice == "4":
        print("Thank you for using the To-Do List!")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 4.")



