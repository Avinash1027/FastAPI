from src.db.base import Base
from sqlalchemy import Column, Integer, String, VARCHAR, DateTime, text, TIMESTAMP
from datetime import datetime
import uuid

class Book(Base):
    __tablename__="books"
    id=Column(Integer, primary_key=True, index=True,autoincrement=True)
    title=Column(String, nullable=False)
    author=Column(String, nullable=True)
    publisher=Column(String, nullable=True)
    published_date= Column(TIMESTAMP(timezone=True),nullable=False)
    page_count=Column(Integer, nullable=True)
    language=Column(String, nullable=True)
    # created_at = Column(
    # DateTime(timezone=True),
    # server_default=text("NOW()"),
    # nullable=False
    # )

    # updated_at = Column(
    # DateTime(timezone=True),
    # server_default=text("NOW()"),
    # onupdate=text("NOW()"),
    # nullable=False
    # )
# good for representation or logging
def __repr__(self):
    return f"<Book {self.title}>"

