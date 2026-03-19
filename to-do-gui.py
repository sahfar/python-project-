from tkinter import *

tasks = []

def add_task():
    task = entry_task.get().strip()
    if task:
        tasks.append(task)
        listbox.insert(END, f"{len(tasks)}. {task}")
        entry_task.delete(0, END)

def refresh_list():
    listbox.delete(0, END)
    for i, task in enumerate(tasks, 1):
        listbox.insert(END, f"{i}. {task}")

def update_task():
    try:
        index = listbox.curselection()[0]
        new_task = entry_task.get().strip()
        if new_task:
            tasks[index] = new_task
            refresh_list()
            entry_task.delete(0, END)
    except IndexError:
        pass

def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        refresh_list()
    except IndexError:
        pass

root = Tk()
root.title("To Do List")
root.geometry("400x400")

Label(root, text="TO DO LIST", font=("Arial", 16)).pack(pady=10)
Label(root, text="Enter Task").pack()

entry_task = Entry(root, width=30)
entry_task.pack(pady=5)

Button(root, text="Add Task", command=add_task).pack(pady=5)
Button(root, text="Update Task", command=update_task).pack(pady=5)
Button(root, text="Delete Task", command=delete_task).pack(pady=5)

listbox = Listbox(root, width=40, height=10)
listbox.pack(pady=10)

root.mainloop()
