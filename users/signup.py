import getpass
import hashlib
import csv
import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)


def signup():
    email = input("Enter your email: ")
    passwd = getpass.getpass("enter your passwd: ")
    hash = hashlib.sha256(passwd.encode()).hexdigest()
    with open("users/users.csv", "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([email, hash])
