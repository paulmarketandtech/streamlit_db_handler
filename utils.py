import os
import sqlite3

from dotenv import load_dotenv

load_dotenv()
conn = sqlite3.connect(os.getenv("DB_PATH_HUB"), check_same_thread=False)
