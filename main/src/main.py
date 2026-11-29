import sys
import json
from pathlib import Path

task = {
    "id": "",
    "description": "",
    "status": "todo"
}

def is_valid_command(command):
    return command in ["add", "list"]

def load_tasks():

    file_path = Path("tasks.json")

    if not file_path.exists():
        return []
    
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)
    
    return tasks


def add_task(description):
    tasks = load_tasks()

    task = {
        "id": len(tasks) + 1,
        "description": description,
        "status": "todo"
    }
    
    tasks.append(task)
    save_tasks(tasks)

    print("Tarefas criadas com sucesso!")

def save_tasks(tasks):

    with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)

def list_task():
         
    tasks = load_tasks()

    if not tasks:
        print("Nenhuma tarefa cadastrada.")
        return
    
    for t in tasks:
        print(f"ID: {t['id']}")
        print(f"Descrição: {t['description']}")
        print(f"Status: {t['status']}")

if len(sys.argv) < 2:
    print ("Insira um comando")
    sys.exit(1)

if not is_valid_command(sys.argv[1]):
    print("Comando invalido")
    sys.exit(1)

command = sys.argv[1]

if len(sys.argv) < 3 and command != "list":
    print("Insira uma descrição")
    sys.exit(1)

if command == "add":
    add_task(sys.argv[2])
elif command == "list":
    list_task()

