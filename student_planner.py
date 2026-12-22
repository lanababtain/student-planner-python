# Student Planner - CSC 111 Project (King Saud University)
# By: Lana Albabtain & Hoor Alshathri

# check if the date is written like DD/MM/YYYY
def valid_date(date):
    if len(date) != 10:
        return False
    if date[2] != "/" or date[5] != "/":
        return False
    if not date[:2].isdigit():
        return False
    if not date[3:5].isdigit():
        return False
    if not date[6:10].isdigit():
        return False
    return True

# ask the user for the task id and make sure it's a positive number
def get_task_id():
    id_input= input("Enter task ID: ").strip()
    # isdigit() makes sure it's only numbers so "abc" or "-3" won't crash int()
    if id_input.isdigit() and int(id_input) > 0:
        return int(id_input)
    print("Invalid task ID. Please enter a positive whole number.")
    return None

# show the menu options
def display_menu():
    print("STUDENT PLANNER")
    print("-" * 40)
    print("1. Add a task")
    print("2. Edit a task")
    print("3. Delete a task")
    print("4. Find a task by ID")
    print("5. List all tasks")
    print("6. List tasks by course")
    print("7. List tasks by priority")
    print("8. Mark a task as completed")
    print("9. View task summary")
    print("10. Exit")
    print("-" * 40)

# ask for the task info and add it to the list
# returns the next id so we don't repeat ids
def add_task(tasks, next_task_id):
    # keep asking until the user types something
    while True:
        title = input("Task title: ").strip()
        if title=="":
            print("The title can't be empty. Please enter a title.")
        else:
            break
    while True:
        course = input("Course name: ").strip()
        if course=="":
            print("The course name can't be empty. Please enter a course.")
        else:
            break
    while True:
        date = input("Due date (DD/MM/YYYY): ").strip()
        if date=="":
            print("The due date can't be empty. Please enter a date.")
        elif not valid_date(date):
            print("That date doesn't match DD/MM/YYYY. Try something like 13/09/2026.")
        else:
            break
    while True:
        priority_choice= input("Priority (1=High, 2=Medium, 3=Low): ").strip()
        if priority_choice=='1':
            priority= 'High'
            break
        elif priority_choice=='2':
            priority= 'Medium'
            break
        elif priority_choice=='3':
            priority= 'Low'
            break
        else:
            print("Please choose 1, 2, or 3 for the priority.")

    # every task is saved as a dictionary
    task= {
        "id": next_task_id,
        "title": title,
        "course": course,
        "due_date": date,
        "priority": priority,
        "status": "Pending"
    }
    tasks.append(task)

    print(f"Task added successfully. Task ID: {next_task_id}")
    # return the next id so the ids stay in order and never repeat
    return next_task_id + 1

# look for the task with this id, return None if we didn't find it
def find_task_by_id(tasks, task_id):
    for task in tasks:
        if task['id']==task_id:
            return task
    # if the loop ends and we didn't find it
    return None

# print the info of one task
def display_task(task):
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Course: {task['course']}")
    print(f"Due date: {task['due_date']}")
    print(f"Priority: {task['priority']}")
    print(f"Status: {task['status']}")

# let the user choose what to change in the task
def edit_task(tasks):
    task_id = get_task_id()
    if task_id is None:
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print("Task not found.")
        return
    print("1. Title")
    print("2. Course")
    print("3. Due date")
    print("4. Priority")
    print("5. Cancel")

    choice = input("Enter your choice: ").strip()
    if choice == "1":
        while True:
            new_title= input("Enter new title: ").strip()
            if new_title =="":
                print("The title can't be empty, please enter a title.")
            else:
                break
        task["title"] = new_title

    elif choice == "2":
        while True:
            new_course= input("Enter new course: ").strip()
            if new_course == "":
                print("The course can't be empty, please enter a course name.")
            else:
                break
        task["course"] = new_course

    elif choice == "3":
        while True:
            date = input("Enter new due date (DD/MM/YYYY): ").strip()
            if date == "":
                print("The due date can't be empty, please enter a date.")
            elif not valid_date(date):
                print("That date doesn't match DD/MM/YYYY. Try something like 13/09/2026.")
            else:
                break

        task["due_date"] = date

    elif choice == "4":
        while True:
            priority_choice = input("Priority (1=High, 2=Medium, 3=Low): ").strip()
            if priority_choice == "1":
                priority = "High"
                break
            elif priority_choice == "2":
                priority = "Medium"
                break
            elif priority_choice == "3":
                priority = "Low"
                break
            else:
                print("Please choose 1, 2, or 3 for the priority.")
        task["priority"] = priority

    elif choice == "5":
        return
    else:
        print("Invalid Choice")
        return
    print("Task updated successfully.")

# find the task by id and remove it
def delete_task(tasks):
    task_id = get_task_id()
    if task_id is None:
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print("Task not found.")
        return
    tasks.remove(task)
    print("Task deleted successfully.")

# print all the tasks we have
def list_all_tasks(tasks):
    if tasks == []:
        print("No tasks to display")
    else:
        print("--- All Tasks ---")
        for task in tasks:
            display_task(task)
            print("-" * 40)

# show the tasks of a course (capital or small letters doesn't matter)
def list_tasks_by_course(tasks):
    while True:
        search_course= input("Course name: ").strip()
        if search_course =="":
            print("The course name can't be empty. Please enter a course.")
        else:
            break

    # count how many tasks we found, if 0 we print not found
    count=0
    for task in tasks:
        if task['course'].lower() == search_course.lower():
            display_task(task)
            print("-" * 40)
            count += 1
    if count==0:
        print("No tasks found for this course.")

# show the tasks that have the priority the user picked
def list_tasks_by_priority(tasks):
    while True:
        priority_choice = input("Priority (1=High, 2=Medium, 3=Low): ").strip()
        if priority_choice == '1':
            priority = 'High'
            break
        elif priority_choice == '2':
            priority = 'Medium'
            break
        elif priority_choice == '3':
            priority = 'Low'
            break
        else:
            print("Please choose 1, 2, or 3 for the priority.")

    count = 0
    for task in tasks:
        if task['priority'] == priority:
            display_task(task)
            print("-" * 40)
            count += 1

    if count == 0:
        print("No tasks found with this priority.")

# change the task status to Completed
def mark_task_completed(tasks):
    task_id = get_task_id()
    if task_id is None:
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print("Task not found.")
        return
    # don't mark it again if its already done
    if task["status"]=="Completed":
        print("Task is already completed")
        return
    task["status"]="Completed"
    print(f"Task {task_id} marked as completed.")

# count the tasks and show the completion percentage
def show_summary(tasks):
    total = len(tasks)
    pending = 0
    completed = 0

    for task in tasks:
        if task["status"]=="Completed":
            completed +=1
        else:
            pending +=1
    # if there are no tasks we show 100% (and we avoid dividing by zero)
    if total>0:
        percentage= (completed/total)*100
    else:
        percentage = 100
    print("--- Task Summary ---")
    print(f"Total tasks: {total}")
    print(f"Pending tasks: {pending}")
    print(f"Completed tasks: {completed}")
    print(f"Completion percentage: {percentage:.1f}%")

# main program, keeps showing the menu until the user picks 10
def main():
    tasks= []
    # ids start from 1
    next_task_id = 1
    # the menu keeps showing until the user picks 10
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        if choice=="1":
            next_task_id = add_task(tasks, next_task_id)
        elif choice=="2":
            edit_task(tasks)
        elif choice=="3":
            delete_task(tasks)
        elif choice=="4":
            task_id = get_task_id()
            if task_id is not None:
                task = find_task_by_id(tasks, task_id)
                if task is None:
                    print("Task not found.")
                else:
                    print("--- Task Details ---")
                    display_task(task)

        elif choice=="5":
            list_all_tasks(tasks)
        elif choice=="6":
            list_tasks_by_course(tasks)
        elif choice=="7":
            list_tasks_by_priority(tasks)
        elif choice=="8":
            mark_task_completed(tasks)
        elif choice=="9":
            show_summary(tasks)
        elif choice=="10":
            print("Exiting Student Planner. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 10.")

main()
