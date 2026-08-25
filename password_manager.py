from cryptography.fernet import Fernet
from getpass import getpass

def create_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def read_key():
    with open("key.key", "rb") as key_file:
        return key_file.read()

key = read_key()
fer = Fernet(key)
def create():
    name = input("Username: ")
    passw = getpass("Password: ")
    with open("password.txt", "a") as file:
        file.write(name + "|" + fer.encrypt(passw.encode()).decode() + "\n")


def view():
    with open("password.txt", "r") as file:
        i = 1
        for line in file.readlines():
            data = line.rstrip()
            name, passw = data.split("|")
            print(f"{i}. Username: {name}\n   Password: {fer.decrypt(passw.encode()).decode()}")
            i += 1

while True:
    mode = input("Do you want to create a new password or see the existing one(create/view). Press q to exit: ").lower()

    if mode == "q":
        break

    if mode == "create":
        create()
    elif mode == "view":
        view()
    else:
        print("Invalid mode")
        continue