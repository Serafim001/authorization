import os
from cryptography.fernet import Fernet
from main import load_key


def authorization(login, password, fernet):
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            info = line.rstrip()
            user_login,user_password=info.split("|")
            if login == user_login and password == fernet.decrypt(user_password.encode()).decode():
                return True
    return False


def main():
    key = load_key()
    fernet = Fernet(key)
    while True:
        login = input("Введите логин: ")
        password = input("Введите пароль: ")
        if authorization(login, password, fernet):
            print("Вы авторизованны")
            break
        else:
            print("Проверьте логин и пароль")


if __name__ == '__main__':
    main()