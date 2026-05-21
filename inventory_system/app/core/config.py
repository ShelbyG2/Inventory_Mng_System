"""
// This file gets the enviroment variables from the .env file
// Can be imported anywhere
"""
import os


DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./inventory.db')

""" CHECK TYPE OF DATABASE """
if DATABASE_URL and DATABASE_URL.startswith('postgres://'):
    DATABASE_URL = DATABASE_URL.replace('postgres://', 'postgresql://', 1)

""" GLOBAL VARIABLES CONFIGS """
SECRET_KEY = os.getenv("SECRET_KEY", "change_this_secret_to_a_strong_random_value")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))
REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)
