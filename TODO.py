import sqlite3

# Initialize and connect to SQLite database (file: todo.db)
conn = sqlite3.connect('todo.db')
c = conn.cursor()

# Create table if not exists
c.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL
    )
''')
conn.commit()

def load_tasks():
    c.execute('SELECT task FROM tasks')
    rows = c.fetchall()
    return [row[0] for row in rows]

def save_task(task):
    c.execute('INSERT INTO tasks (task) VALUES (?)', (task,))
    conn.commit()

def delete_task(task):
    c.execute('DELETE FROM tasks WHERE task = ?', (task,))
    conn.commit()

todo_list = load_tasks()

def show_list():
    if len(todo_list) == 0:
        print("Your To-Do list is empty.")
    else:
        print("Your To-Do List:")
        for idx, task in enumerate(todo_list, start=1):
            print(f"{idx}. {task}")

def add_task(task):
    todo_list.append(task)
    save_task(task)
    print(f'Added task: "{task}"')

def remove_task(task_number):
    if 0 < task_number <= len(todo_list):
        task = todo_list.pop(task_number - 1)
        delete_task(task)
        print(f'Removed task: "{task}"')
    else:
        print("Invalid task number.")

def main():
    print("Welcome to the Persistent To-Do List Application")
    while True:
        print("\nOptions: [1] Show List [2] Add Task [3] Remove Task [4] Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            show_list()
        elif choice == '2':
            task = input("Enter new task: ")
            add_task(task)
        elif choice == '3':
            try:
                task_number = int(input("Enter task number to remove: "))
                remove_task(task_number)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '4':
            print("Exiting the To-Do List Application. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

    # Close DB connection when done
    conn.close()

if __name__ == "__main__":
    main()
