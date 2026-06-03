from pathlib import Path
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text


ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_PATH)

USER = os.getenv("user") or os.getenv("USER")
PASSWORD = os.getenv("password") or os.getenv("PASSWORD")
IP = os.getenv("ip") or os.getenv("IP")
SCHEMA = os.getenv("schema") or os.getenv("SCHEMA")

DATABASE_URL = f"mysql+pymysql://{USER}:{PASSWORD}@{IP}:3306/{SCHEMA}"

"""
# Valida se a conexão com o banco de dados está funcionando corretamente

def get_db_connection():
    try:
        engine = create_engine(DATABASE_URL, pool_pre_ping=True)
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print(f"Conexão bem-sucedida com o IP {IP}")
        return engine
    except Exception as e:
        print(f"Falha na conexão com o IP {IP}: {e}")
        raise
"""

def get_db_connection():
    engine = create_engine(DATABASE_URL, pool_pre_ping=True)
    return engine