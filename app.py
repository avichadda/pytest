import os
import getpass
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)


def signup(email, password):

    response = supabase.auth.sign_up({
        "email": email,
        "password": password
    })

    return response


email = input("Enter your email: ")
password = getpass.getpass("Enter your password: ")

result = signup(email, password)

print(result)
