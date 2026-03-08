from storage import load_tasks, save_tasks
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
def add_task(tasks, title, priority):
    if not title.strip():
        print("Нельзя добавить пустую задачу.")
        return
    tasks.append({
        "title": title,
        "done": False,
        "priority": priority
    })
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
def show_by_priority():
    tasks = load_tasks()
    if not tasks:
        print("Список задач пуст.")
        return
    sorted_tasks = sorted(
        tasks,
        key=lambda task: int(task["priority"]),
        reverse=True
    )

    print("\nЗадачи по приоритету:")
    for i, task in enumerate(sorted_tasks, 1):
        status = "*" if task["done"] else " "
        print(f'{i}. {status} {task['title']} (Приоритет: {task["priority"]})')