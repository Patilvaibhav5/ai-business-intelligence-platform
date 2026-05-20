import os
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv

load_dotenv()

from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

DB_USER = "root"
DB_PASSWORD = "ROOT"
DB_HOST = "localhost"
DB_NAME = "sales_db"

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

engine = create_engine(DATABASE_URL)