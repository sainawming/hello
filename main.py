# Task Management System
tasks = [
    {
        "id": 0,
        "name": "Learn Python",
        "description": "Study Python For Backend Development",
        "priority": "High",
        "completed": False,
        "due_date": None
    },
    {
        "id": 1,
        "name": "Learn MySQL",
        "description": "Study database Fantastic MySQL",
        "priority": "Medium",
        "completed": False,
        "due_date": None
    }
]

print("Welcome to the Task Management System!")
# print(tasks)

# CREATE
def create_task(tasks, name, description, priority):

    new_id = max (
        (task["id"] for task in tasks),
        default=0
    ) + 1

    new_task = {
        'id': new_id,
        'name': name,
        'description': description,
        'priority': priority,
        'completed': False,
        'due_date': None
    }

    tasks.append(new_task)

    return new_task

#Read Tasks
def read_tasks(tasks):

    for task in tasks:

        print(task)

read_tasks(tasks)

