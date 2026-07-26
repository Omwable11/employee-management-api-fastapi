from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    password = Column(String, nullable=False)

    role = Column(String, nullable=False)

    is_active = Column(Boolean, default=True)

    department_id = Column(
    Integer,
    ForeignKey("departments.id"),
    nullable=True
)
    department = relationship(
    "Department",
    back_populates="employees"
)