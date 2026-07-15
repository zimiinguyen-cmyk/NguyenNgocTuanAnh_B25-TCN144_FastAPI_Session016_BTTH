from sqlalchemy import Column, Integer, ForeignKey
from database import Base

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    driver_id = Column(Integer, ForeignKey("drivers.id"))
    car_id = Column(Integer, ForeignKey("cars.id"))