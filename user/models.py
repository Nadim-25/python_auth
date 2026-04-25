from sqlalchemy import Column, Integer, String, Boolean
from utils.db import Base


class UserModel(Base):
    __tablename__ = "user_table"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    username = Column(String, nullable=False)
    hashed_password = Column(String)
    email = Column(String, nullable=False)