
import csv
import getpass
import hashlib
import os


def signup(writer):
    email = input("Enter your email: ")
    rawpwd = getpass.getpass("Enter your new password: ")

    password_hash = hashlib.sha256(rawpwd.encode()).hexdigest()

    writer.writerow([email, password_hash])

    print("Signup successful!")


file_exists = os.path.exists("data.csv")

with open("data.csv", "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow(["email", "pwd_hash"])

    signup(writer)
