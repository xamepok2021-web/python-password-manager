FILE_NAME = "tasks.txt"
def load_tasks():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []
def save_tasks(tasks_to_save):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks_to_save:
            file.write(task + "\n")
import os
if not os.path.exists("tasks.txt"):
    open("tasks.txt", "w", encoding="utf-8").close()
tasks = load_tasks()
def show_tasks():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = file.readlines()
            if not tasks:
                print("Список задач пуст.")
                return
            print("\nВаши задачи:")
            for i, task in enumerate(tasks, 1):
                task = task.strip()
                if not task.startswith("["):
                    task = "[ ] " + task
                print(f"{i}. {task}")
    except FileNotFoundError:
        print("Файл с задачами не найден.")
def delete_task():
    tasks = load_tasks()
    show_tasks()
    try:
        number = int(input("Введите номер задачи для удаления: "))
        with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = file.readlines()
        if number < 1 or number > len(tasks):
            print("Нет такой задачи.")
            return
        tasks.pop(number - 1)
        with open("tasks.txt", "w", encoding="utf-8") as file:
            file.writelines(tasks)
        print("Задача удалена.")
    except ValueError:
        print("Пожалуйста, введите корректный номер.")
def complete_task():
    tasks = load_tasks()
    show_tasks()
    num = int(input("Номер задачи: ")) - 1
    if 0 <= num < len(tasks):
        if tasks[num].startswith("[ ]"):
         tasks[num] = tasks[num].replace("[ ]", "[*]", 1)
        save_tasks(tasks)
        print("Задача отмечена как выполненная.")
    else:
        print("Задача уже выполнена.")
def add_task(task):
    if not task.strip():
        print("Нельзя добавить пустую задачу.")
        return
    tasks = load_tasks()
    tasks.append("[ ] " + task.strip())
    save_tasks(tasks)
    print("Задача добавлена.")   
def search_tasks():
    keyword = input("Введите ключевое слово для поиска: ").strip()
    if not keyword:
        print("Ключевое слово не может быть пустым.")
        return
    with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = file.readlines()
    found = False
    print("\nНайденные задачи:")
    for i, task in enumerate(tasks, 1):
            if keyword in task.lower():
                print(f"{i}. {task.strip()}")
                found = True
    if not found:
            print("Файл с задачами не найден.")
def show_completed():
    with open("tasks.txt", "r", encoding="utf-8") as file:
        tasks = file.readlines()
    print("\nВыполненные задачи:")
    found = False
    for i, task in enumerate(tasks, 1):
        if task.startswith("[*]"):
            print(f"{i}. {task.strip()}")
            found = True
    if not found:
        print("Нет выполненных задач.")
def show_uncompleted():
    with open("tasks.txt", "r", encoding="utf-8") as file:
        tasks = file.readlines()
    print("\nНевыполненные задачи:")
    found = False
    for i, task in enumerate(tasks, 1):
        if task.startswith("[ ]"):
            print(f"{i}. {task.strip()}")
            found = True
    if not found:
        print("Все задачи выполнены ****.") 
def edit_task():
    show_tasks()
    try:
        number = int(input("Введите номер задачи для редактирования: "))
        with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = file.readlines()
        if number < 1 or number > len(tasks):
            print("Нет такой задачи.")
            return
        old_task = tasks[number - 1].strip()
        new_text = input("Введите новое описание задачи: ").strip()
        if not new_text:
            print("Пустой текстю.Отмена.")
            return
        status = "[ ]"
        if old_task.startswith("[*]"):
            status = "[*]"
        tasks[number - 1] = f"{status} {new_text}\n"
        with open("tasks.txt", "w", encoding="utf-8") as file:
            file.writelines(tasks)
        print("Задача отредактирована.")
    except ValueError:
        print("Пожалуйста, введите корректный номер.") 
def clear_tasks():
    confirm = input("Вы уверены, что хотите удалить все задачи? (да/нет): ").lower()
    if confirm != "да":
        print("Отмена.")
        return
    with open("tasks.txt", "w", encoding="utf-8") as file:
        pass
        print("Все задачи удалены.")  
while True:
    print("\nМеню:")
    print("1. Показать задачи")
    print("2. Добавить задачу")
    print("3. Удалить задачу")
    print("4. Отметить задачу как выполненную")
    print("5. Выйти")
    print("6. Поиск задач")
    print("7. Показать выполненные")
    print("8. Показать невыполненные")
    print("9. Редактировать задачу")
    print("10. Очистить все задачи")
    choice = input("Выберите действие (1-10): ")
    if choice == "1":
        show_tasks()
    elif choice == "2":
        new_task = input("Введите новую задачу: ")
        tasks.append(f"[ ] {new_task}")
        save_tasks(tasks)
    elif choice == "3":
        delete_task()
    elif choice == "4":
        complete_task()
    elif choice == "5":
        print("Выход из программы.")
    elif choice == "6":
        search_tasks()
    elif choice == "7":
        show_completed()
    elif choice == "8":
        show_uncompleted()

    elif choice == "9":
        edit_task()
    elif choice == "10":
        clear_tasks()
        break
    else:
        print("Неверный выбор. Пожалуйста, выберите 1, 2 или 10.")