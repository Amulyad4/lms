import os
from supabase import create_client, Client  # type: ignore # pip install supabase
from dotenv import load_dotenv  # type: ignore # pip install python-dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)