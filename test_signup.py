import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

print("Attempting signup to test trigger...")
try:
    res = supabase.auth.sign_up({
        "email": "test_trigger_123@example.com",
        "password": "password123",
        "options": {
            "data": {"name": "Trigger Test User"}
        }
    })
    print("Signup call initiated.")
    if res.user:
        print(f"Success! User created: {res.user.id}")
    else:
        print("Response received but no user found (maybe needs confirmation).")
except Exception as e:
    print(f"Error during signup: {e}")
