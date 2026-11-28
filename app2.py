import getpass
import requests
from dotenv import load_dotenv
import os
import hashlib

load_dotenv()

username = os.getenv("username")
pwd_hash = os.getenv("pwd_hash")


def login():
    usrname_pr = input("Please enter your username: ")
    pwd_pr = getpass.getpass("Please enter your password: ")
    pwd_pr_hash = hashlib.sha256(pwd_pr.encode()).hexdigest()
    return pwd_pr_hash, usrname_pr


tries = 0
while True:
    pwd_pr_hash, username_pr = login()
    if username_pr == username:
        print("Welcome,", username, "!")
        break
    elif tries > 5:
        print("You have passed the limit of 5 tries!")
        break
    else:
        tries += 1
        print("Incorrect! You have", 5-tries, "left.")
