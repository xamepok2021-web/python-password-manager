import json
def save_tasks(tasks):
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)
def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
tasks = load_tasks()
from tasks import *
def get_int(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        else:
            print("% Введите число")
def get_text(prompt):
    while True:
        text = input(prompt) .strip()
        if text:
            return text
        else:
            print("% Текст не можит быть пустым")
def get_priority():
    while True:
        value = input("Приоритет (1-5): ")
        if value.isdigit():
            value = int(value)
            if 1 <= value <= 5:
                return value
        print("% Введите число от 1 до 5")
def get_task_index(tasks):
    while True:
        index = input("Номер задачи: ")
        if index.isdigit():
            index = int(index)
            if 1 <= index <= len(tasks):
                return index - 1
            print("% Неверный номер задачи")
def show_tasks(tasks):
    if not tasks:
        print("** Список задач пуст")
        return
    print("\n Список задач:")
    for i, task in enumerate(tasks, start=1):
        status = "OK" if task["done"] else "*%*"
        print(f"{i}. {status} {task['title']} (приоритет {task['priority']})")
def show_menu():
    while True:
       print("\n" + "=" * 30)
       print(" ToDo Менеджер")
       print("=" * 30)
       print("\nМеню:")
       print("1. Показать задачи")
       
       print("2. Добавить задачу")
       
       print("3. Удалить задачу")
      
       print("4. Отметить задачу как выполненную")
       
       print("5. Выйти")
       
       print("6. Поиск задач")
       
       print("7. Показать выполненные")
       
       print("8. Показать невыполненные")
       
       print("9. Покаать задачи по приоритету")
       
       print("10. Очистить все задачи")
       choice = input("Выберите действие (1-10): ")
       if choice == "1":
              show_tasks()
              input("\nНажми Enter для продолжения...")
       elif choice == "2":
            title = input("Введите новую задачу: ")
            prioriti = input("Введите приоритет (1-3): ")
            add_task(tasks, title, prioriti)
            input("\nНажми Enter для продолжения...")
            save_tasks(tasks)
       elif choice == "3":
            delete_task()
            input("\nНажми Enter для продолжения...")
       elif choice == "4":
            complete_task()
            input("\nНажми Enter для продолжения...")
       elif choice == "5":
             print("Выход из программы.")
             input("\nНажми Enter для продолжения...")
       elif choice == "6":
             search_tasks()
             input("\nНажми Enter для продолжения...")
       elif choice == "7":
             show_completed()
             input("\nНажми Enter для продолжения...")
       elif choice == "8":
             show_uncompleted()
             input("\nНажми Enter для продолжения...")
       elif choice == "9":
             show_by_priority()
             input("\nНажми Enter для продолжения...")
       elif choice == "10":
             clear_tasks()
             input("\nНажми Enter для продолжения...")
             break
       else:
             print("Неверный пунк меню")
if __name__ == "__main__":
    show_menu()
