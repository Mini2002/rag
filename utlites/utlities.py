import os
from dotenv import load_dotenv

START = "\033[90m"
END = "\033[0m"

def log(text):
    if os.getenv("DEBUG") == "True":
        print(f" {START}{text}{END}")