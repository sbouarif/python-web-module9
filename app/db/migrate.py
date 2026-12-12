from sqlalchemy import inspect, text

from app.db.database import engine
from app.models.user import Base
from app.models.calculation import Calculation


def prepare_database():
    Base.metadata.create_all(bind=engine)

    if "user_id" not in {column["name"] for column in inspect(engine).get_columns("calculations")}:
        with engine.begin() as connection:
            connection.execute(text(
                "ALTER TABLE calculations ADD COLUMN user_id INTEGER REFERENCES users(id)"
            ))
