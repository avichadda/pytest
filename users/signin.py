import getpass
import csv
import hashlib


def signin():
    email = input("Please enter your email: ")
    passwd = getpass.getpass("Please enter your password: ")
    passwd_hash = hashlib.sha256(passwd.encode()).hexdigest()
    with open("users/users.csv", "r")as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == email and row[1] == passwd_hash:
                print("Login Successful!")
                return True
            else:
                print("Invalid Email or password")
                return False
