from colorama import Fore, Style, init
init()
import pyperclip
from generator import generate_password
from getpass import getpass
import hashlib
import os
from storage import load_data, save_data

HASH_FILE = "master.hash" 

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def setup_master_password():
    password = getpass("Установите мастер-пароль: ")
    hashed = hash_password(password)

    with open(HASH_FILE, "w") as f:
        f.write(hashed)

    print("Мастер-пароль установлен.")

def verify_master_password():
    with open(HASH_FILE, "r") as f:
        stored_hash = f.read()

    attempts = 3

    while attempts > 0:
        entered = getpass("Введите мастер-пароль: ")

        if hash_password(entered) == stored_hash:
            print("Доступ разрешен.")
            return True
        attempts -= 1
        print(f"Неверный мастер-пароль. Осталось попыток: {attempts}")

    return False

def menu():

    print(Fore.CYAN + "\n===== PASSWORD MANAGER =====" + Style.RESET_ALL)

    print(Fore.YELLOW + "1." + Style.RESET_ALL, " Добавить сервис")
    print(Fore.YELLOW + "2." + Style.RESET_ALL, " Показать все сервисы")
    print(Fore.YELLOW + "3." + Style.RESET_ALL, " Найти сервис")
    print(Fore.YELLOW + "4." + Style.RESET_ALL, " Удалить сервис")
    print(Fore.YELLOW + "5." + Style.RESET_ALL, " Выйти")
    print(Fore.YELLOW + "6." + Style.RESET_ALL, " Сгенерировать пароль")

def main():   

    if not os.path.exists(HASH_FILE):
        setup_master_password()

    if not verify_master_password():
        return

    data = load_data()

    while True:
        menu()
        choice = input("Выберите действие (1-5): ")

        if choice == "1":

            service = input("Сервис: ")
            login = input("Логин: ")
            password = getpass("Пароль: ")

            data[service] = {"login": login, "password": password}
            save_data(data)
        elif choice == "2":
            for service, info in data.items():
                print(service, info["login"], "*" * len(info["password"]))

        elif choice == "3":

            service = input("Введите название сервиса для поиска: ")
            
            if service in data:
                
                password = data[service]["password"]

                print(Fore.GREEN + "Сервис найден." + Style.RESET_ALL)
                print("Логин:", data[service]['login'])
                print("Пароль:", "*" * len(password))

                copy = input("Скопировать пароль в буфер обмена? (y/n): ")

                if copy.lower() == "y":
                    pyperclip.copy(password)
                    print("Пароль скопирован в буфер обмена.")
            else:
                print(Fore.RED + "Сервис не найден." + Style.RESET_ALL)

        elif choice == "4":

            service = input("Введите название сервиса для удаления: ")
            if service in data:
                del data[service]
                save_data(data)
        elif choice == "5":
            break
        
        elif choice == "6":
            lenght = input("Введите длину пароля (по умолчанию 12): ")
            if lenght == "":
                lenght = 12
            else:
                lenght = int(lenght)
            password = generate_password(lenght)
            print("\nСгенерированный пароль:")
            print(password)

if __name__ == "__main__":
    main()