import requests
import os
from dotenv import load_dotenv
from rich import print
load_dotenv()
api_key = os.getenv("zapi_key")
print(api_key)