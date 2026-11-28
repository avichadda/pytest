import getpass
import hashlib
import csv


def signup():
    email = input("Enter your email: ")
    passwd = getpass.getpass("enter your passwd: ")
    hash = hashlib.sha256(passwd.encode()).hexdigest()
    with open("users/users.csv", "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([email, hash])
