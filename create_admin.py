import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

email = "jithingk831733@gmail.com"
password = "password123" # User can change this later

print(f"Creating account for {email}...")
try:
    res = supabase.auth.sign_up({
        "email": email,
        "password": password,
        "options": {
            "data": {"name": "Admin Jithin"}
        }
    })
    if res.user:
        print(f"Success! Account created with ID: {res.user.id}")
    else:
        print("Account created (check email for confirmation or manual confirm in DB).")
except Exception as e:
    print(f"Error: {e}")
