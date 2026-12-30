from sqlalchemy import create_engine, text
from config import Config

engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Database Connected Successfully!")
        print("Test Result:", result.fetchone())

except Exception as e:
    print("Database Connection Failed!")
    print(e)