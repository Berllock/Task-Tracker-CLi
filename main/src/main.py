import sys
import json
from pathlib import Path

tasks = []

task = {
    "id": "",
    "description": "",
    "status": "todo"
}

def is_valid_command(command):
    if command != "add":
        return False
    
    return True 

if len(sys.argv) < 2:
    print ("Insira um comando")
    sys.exit(1)

if not is_valid_command(sys.argv[1]):
    print("Comando invalido")
    sys.exit(1)

if len(sys.argv) < 3:
    print("Insira uma descrição")
    sys.exit(1)

task["description"] = sys.argv[2]

file_path = Path("tasks.json")

if file_path.exists():
    print("O arquivo existe")
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)
else:
    print("O arquivo não existe")

task["id"] = len(tasks) + 1
tasks.append(task)

with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)

print("Tarefas criadas com sucesso!")


