import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
TIMEOUT = os.getenv("TIMEOUT")
DEFAULT_HEADERS = {
    "Accept": "application/json",
    "User-Agent": os.getenv("USER_AGENT"),
}
