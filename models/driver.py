# Phần 1:
# 1. Điền loại quan hệ:
# | Cặp đối tượng  | Loại quan hệ |
# | Fleet – Driver | **1 - N**    |
# | Driver – Car   | **N - N**    |

# 2. Trả lời câu hỏi thiết kế:
# Khóa ngoại phải đặt ở bảng Driver (fleet_id), vì đây là phía Nhiều trong quan hệ 1-N. Mỗi tài xế chỉ thuộc một đội xe, nhưng một đội xe có nhiều tài xế.

# Quan hệ N-N giữa Driver và Car được cấu hình thông qua bảng trung gian Booking.

# Phần 2:
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Driver(Base):
    __tablename__ = "drivers"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20))
    fleet_id = Column(Integer, ForeignKey("fleets.id"))
    fleet = relationship("Fleet", back_populates="drivers")
    cars = relationship(
        "Car",
        secondary="bookings",
        back_populates="drivers"
    )