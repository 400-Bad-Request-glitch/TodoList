#Task class which will help us create a Task Object which will be used in TodoList
class Task:
    #Constructing the Task
    def __init__(self, name, description, priority): #priority assumed low if not mentioned
        self.name = name
        self.status = "Pending"
        self.priority = priority
        self.description = description 

    def mark_completed(self):
        self.status = "Done"
#TodoList is the main class which handles all the Tasks 
class TodoList:
    def __init__(self):
        self.tasks = [] #initialized the tasks list
    #function for adding the tasks
    def add_task(self, name, description,priority):
        task = Task(name,description,priority)
        self.tasks.append(task)
        print(f"Task '{name}' added successfully!")
    #function for viewing the tasks
    def view_tasks(self):
        #if the task list is empty
        if not self.tasks:
            print("No tasks available.")
            return

        # High priority tasks shown first
        high_tasks = [t for t in self.tasks if t.priority.lower() == "high" and t.status == "Pending"]
        low_tasks1 = [t for t in self.tasks if t.priority.lower() == "low" and t.status == "Pending"]
        
        completed_tasks = [t for t in self.tasks if t.status == "Done"]

        ordered_tasks = high_tasks + low_tasks1 + completed_tasks

        print("\n--- To-Do List ---")
        print("Total Tasks: ",ordered_tasks.__len__())
        
        cnt=0 #for showing the event number
        for t in ordered_tasks:
            print("-"*30)
            cnt+=1
            print("event number: ",cnt)
            print("event Name: ",t.name)
            print("event Status: ",t.status)
            print("event Priority: ",t.priority)
            print("event Description: ",t.description)
        print("-"*30)
    #function for finding the tasks
    def find_task(self, task_name):
        i=0
        for t in self.tasks:
            if t.name.lower() == task_name.lower():
                return i
            i+=1
        return None
    #marking the pending tasks to completed
    def mark_task_completed(self, task_name):
        idx = self.find_task(task_name)
        if idx is not None:
            self.tasks[idx].mark_completed()
            print(f"Task '{task_name}' marked as completed.")
        else:
            print("Task not found!")
    #deleting the task
    def delete_task(self, task_name):
        idx = self.find_task(task_name)
        if idx is not None:
            removed_task = self.tasks.pop(idx)
            print(f"Task '{removed_task.name}' deleted successfully.")
        else:
            print("Task not found!")


def main():
    todo = TodoList() #created the TodoList object
    #while loop for handling the user inputs
    while True:
        print("\n==== TO-DO LIST MENU ====")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Mark Task as Completed ")
        print("4. Delete Task ")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            name = input("Enter task name: ")
            priority = input("Enter priority(optional) (high/low): ") or "low"
            if priority.lower() not in ["high", "low"]:
             priority = "low"#handled any invalid priority set by user
            description = input("Enter description (optional): ") or "No Description Added"
            todo.add_task(name,description,priority)
        elif choice == "2":
            todo.view_tasks()
        elif choice == "3":
            task_name = input("Enter task name to mark completed: ")
            todo.mark_task_completed(task_name)
        elif choice == "4":
            task_name = input("Enter task name to delete: ")
            todo.delete_task(task_name)
        elif choice == "5":
            print("Exiting program.....")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
