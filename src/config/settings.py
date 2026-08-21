import os

from dotenv import load_dotenv

load_dotenv()

KIS_MODE = os.getenv("KIS_MODE")

KIS_APP_KEY = os.getenv("KIS_APP_KEY")
KIS_APP_SECRET = os.getenv("KIS_APP_SECRET")
