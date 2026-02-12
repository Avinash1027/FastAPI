from pydantic import Field
from datetime import datetime
from src.db.base import Base
from sqlalchemy import Column, Integer, String, Boolean
class User(Base):
    __tablename__="users"
    id= Column(Integer, primary_key=True, autoincrement=True)
    username= Column(String, nullable=False)
    email= Column(String, nullable=True)
    is_verified=Column(Boolean, default=False)
    password_hash= Column(String, nullable=False)

    def __repr__(self):
        return f"<User {self.username}>"
