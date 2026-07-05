from sqlalchemy import Column, Integer, String, Date, Time
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True)
    employee_name = Column(String)
    date = Column(Date)
    check_in = Column(Time)
    check_out = Column(Time)