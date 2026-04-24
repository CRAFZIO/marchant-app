import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

print(f"URL: {url}")
try:
    supabase = create_client(url, key)
    res = supabase.table("profiles").select("*").limit(1).execute()
    print("Connection successful!")
    print(res.data)
except Exception as e:
    print(f"Error: {e}")
