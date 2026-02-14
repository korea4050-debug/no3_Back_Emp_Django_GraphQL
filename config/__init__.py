import os

from dotenv import load_dotenv
from mongoengine import connect

# Load .env
load_dotenv()

connect(
    db=os.getenv("DB_NAME"),
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=27017,
    authentication_source="admin"
)
