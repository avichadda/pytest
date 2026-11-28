import os
from supabase import create_client
from dotenv import load_dotenv
import json
import csv


load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

# response = supabase.table("notes").select("*").execute()
# data = response.data
# print(data)

data = {
    "title": "Learning Python",
    "content": "Learning Supabase insert"
}
response = supabase.table("notes").insert(data).execute()
print(response.data)
