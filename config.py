import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
TIMEOUT = float(os.getenv("TIMEOUT", "10.0"))
DEFAULT_HEADERS = {
    "Accept": "application/json",
    "User-Agent": os.getenv("USER_AGENT"),
}
