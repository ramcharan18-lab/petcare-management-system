
from database import Base

from sqlalchemy import Column, Integer, String, DECIMAL, Text


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    phone = Column(String(15))
    address = Column(String(255))
    image = Column(String(10000))


class Pet(Base):
    __tablename__ = "pets"

    pet_id = Column(Integer, primary_key=True, index=True)
    pet_name = Column(String(100), nullable=False)
    pet_type = Column(String(50))
    breed = Column(String(100))
    age = Column(Integer)
    gender = Column(String(20))
    image_url = Column(Text)


class PetProductFood(Base):
    __tablename__ = "pets_products_food"

    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(100), nullable=False)
    category = Column(String(50))
    description = Column(Text)
    quantity = Column(Integer, default=1)
    price = Column(DECIMAL(10, 2))
    image_url = Column(Text)
