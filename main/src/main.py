import sys
import json
from pathlib import Path
from datetime import datetime, timezone

def is_valid_command(command):
    return command in ["add", "list", "update", "delete", "mark-in-progress", "mark-done"]

def create_id(tasks):
    if not tasks:
        next_id = 1
        return next_id
    else: 
        next_id = [task["id"] for task in tasks]
        return max(next_id) + 1

def load_tasks():

    file_path = Path("tasks.json")

    if not file_path.exists():
        return []
    
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)
    
    return tasks

def add_task(description):
    tasks = load_tasks()
    now = datetime.now(timezone.utc).isoformat()

    task = {
        "id": create_id(tasks),
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }
    
    tasks.append(task)
    save_tasks(tasks)

    print("Tarefas criadas com sucesso!")

def save_tasks(tasks):

    with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)

def list_task(status=None):
    VALID_STATUS = ["todo", "in-progress", "done"]
    
    tasks = load_tasks()

    if status is not None and status not in VALID_STATUS:
            print("Status inválido.")
            return

    if status is not None:
        tasks = [
            task for task in tasks
            if task["status"] == status
        ]

    if not tasks:
            print("Nenhuma tarefa cadastrada.")
            return

    for t in tasks:
        print(f"ID: {t['id']}")
        print(f"Descrição: {t['description']}")
        print(f"Status: {t['status']}")
        print(f"Data de criação: {t['createdAt']}")
        print(f"Data de edição: {t['updatedAt']}")


def update_task(task_id, description):
    tasks = load_tasks()

    for task in tasks:
        if (task["id"] == task_id):
            task["description"] = description
            updated_time(task)
            save_tasks(tasks)
            
            print("Tarefa atualizada com sucesso") 
            return

    print("Tarefa não encontrada")

def mark_task(task_id, command):
    tasks = load_tasks()

    status_command = {
        "mark-in-progress": "in-progress",
        "mark-done": "done"
    }

    if command not in status_command:
        print("Status inválido")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status_command[command]
            updated_time(task)
            save_tasks(tasks)
            print("Status atualizado com sucesso")
            return

    print("Tarefa não encontrada")

def delete_tasks(task_id):

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Tarefa apagada com sucesso!")
            return

    print("Tarefa não encontrada.")

def validate_int(task_id):
    try:
        return int(task_id)
    except ValueError:
        print("O ID precisa ser um numero inteiro.")
        sys.exit(1)

def updated_time(task):
    task["updatedAt"] = datetime.now(timezone.utc).isoformat()


if len(sys.argv) < 2:
    print ("Insira um comando")
    sys.exit(1)

if not is_valid_command(sys.argv[1]):
    print("Comando invalido")
    sys.exit(1)

command = sys.argv[1]

if command == "add" and len(sys.argv) < 3:
    print("Insira uma descrição")
    sys.exit(1)

if command == "update" and len(sys.argv) < 4:
    print("Informe o ID e a nova descrição.")
    sys.exit(1)

if command == "delete" and len(sys.argv) < 3:
    print("Informe o ID da tarefa.")
    sys.exit(1)

if command in ["mark-done", "mark-in-progress"] and len(sys.argv) < 3:
    print("Informa o ID da tarefa")
    sys.exit(1)

if command == "add":
    add_task(sys.argv[2])
elif command == "list":
    if len(sys.argv) > 2:
        list_task(sys.argv[2])
    else:
        list_task()
elif command == "update":
    task_id = validate_int(sys.argv[2])
    update_task(task_id, sys.argv[3])
elif command == "delete":
    task_id = validate_int(sys.argv[2])
    delete_tasks(task_id)
elif command in ["mark-done", "mark-in-progress"]:
    task_id = validate_int(sys.argv[2])
    mark_task(task_id, sys.argv[1])


