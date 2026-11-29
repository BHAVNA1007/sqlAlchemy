# from sqlalchemy import String, Integer, ForeignKey
# from sqlalchemy.orm import Mapped, mapped_column, relationship

# from db.db_config import Base


# class Student(Base):

#     __tablename__ = "student_alchemy"
#     student_id: Mapped[int] = mapped_column(Integer, primary_key=True)
#     student_name: Mapped[str] = mapped_column(String(100), nullable=False)
#     roll_no: Mapped[str] = mapped_column(String(50), nullable=False )

#     skills = relationship("student_skill", back_populates="student")



from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.db_config import Base

class Student(Base):
    __tablename__ = "student_alchemy"
    student_id: Mapped[int]= mapped_column(Integer, primary_key=True)
    student_name: Mapped[str] = mapped_column(String(100), nullable=False)
    roll_no : Mapped[str] = mapped_column(String(50), nullable=False)

    skills = relationship("StudentSkill", back_populates="student")