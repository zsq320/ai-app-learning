import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("MY_API_KEY")
print("API Key:",key)