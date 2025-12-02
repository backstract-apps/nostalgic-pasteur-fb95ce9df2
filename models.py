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




class Departments(Base):
    __tablename__ = 'departments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Employees(Base):
    __tablename__ = 'employees'
    id = Column(Integer, primary_key=True, autoincrement=True )
    department_id = Column(Integer, primary_key=False )
    manager_id = Column(Integer, primary_key=False )
    employee_number = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    user_role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class TimeOffRequests(Base):
    __tablename__ = 'time_off_requests'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    approver_id = Column(Integer, primary_key=False )
    request_type = Column(String, primary_key=False )
    start_date = Column(Date, primary_key=False )
    duration_days = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class PayStubs(Base):
    __tablename__ = 'pay_stubs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    pay_date = Column(Date, primary_key=False )
    gross_pay = Column(Float, primary_key=False )
    net_pay = Column(Float, primary_key=False )
    document_url = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Policies(Base):
    __tablename__ = 'policies'
    id = Column(Integer, primary_key=True, autoincrement=True )
    title = Column(String, primary_key=False )
    category = Column(String, primary_key=False )
    version_number = Column(String, primary_key=False )
    content = Column(String, primary_key=False )
    requires_acknowledgement = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class PolicyAcknowledgements(Base):
    __tablename__ = 'policy_acknowledgements'
    employee_id = Column(Integer, primary_key=True )
    policy_id = Column(Integer, primary_key=True )
    acknowledged_at = Column(DateTime, primary_key=False )


class PerformanceReviews(Base):
    __tablename__ = 'performance_reviews'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    reviewer_id = Column(Integer, primary_key=False )
    review_period = Column(String, primary_key=False )
    overall_rating = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    finalized_at = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


