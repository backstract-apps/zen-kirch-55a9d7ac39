from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Divisions(Base):
    __tablename__ = 'divisions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    location = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Employees(Base):
    __tablename__ = 'employees'
    id = Column(Integer, primary_key=True, autoincrement=True )
    division_id = Column(Integer, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    job_title = Column(String, primary_key=False )
    start_date_dt = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Remunerations(Base):
    __tablename__ = 'remunerations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    effective_date_dt = Column(DateTime, primary_key=False )
    salary_amount = Column(Float, primary_key=False )
    pay_frequency = Column(String, primary_key=False )
    is_current = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class JobOpenings(Base):
    __tablename__ = 'job_openings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    division_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


