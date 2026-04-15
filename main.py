import os
from cryptography.fernet import Fernet


def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)


def load_key():
    with open("key.key", "rb") as f:
        key = f.read()
    return key


def add(fernet):
    login = input("Введите логин: ")
    password = input("Введите пароль: ")
    with open("passwords.txt", "a") as f:
        f.write(f"{login}|{fernet.encrypt(password.encode()).decode()}\n")


def view(fernet):
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            info = line.rstrip()
            login,password=info.split("|")
            print(f"логин: {login}|пароль: {fernet.decrypt(password.encode()).decode()}")


def main():
    if not os.path.exists("key.key"):
        write_key()
    key = load_key()
    fernet = Fernet(key)
    while True:
        choice = int(input("Хотите добавить новый пароль или посмотреть уже существующие 1. Посмотреть, 2. Добавить? нажмите 3 что бы выйти: "))
        if choice == 1:
            view(fernet)
        elif choice == 2:
            add(fernet)
        elif choice == 3:
            break
        else:
            print("Команда не найдена")


if __name__ == '__main__':
    main()

