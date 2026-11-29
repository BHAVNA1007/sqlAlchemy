# from sqlalchemy import String, Integer, ForeignKey
# from sqlalchemy.orm import Mapped, mapped_column, relationship
# from db.db_config import Base


# class StudentSkill(Base):

#     __tablename__ = "student_skill"
#     student_id: Mapped[int] = mapped_column(Integer, ForeignKey("student_alchemy.student_id"), primary_key=True)
#     skill_id: Mapped[int] = mapped_column(Integer, ForeignKey("skill_alchemy.skill_id"), primary_key=True)


#     student = relationship("Student", back_populates="skills")
#     skill = relationship("skill", back_populates="students")



from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.db_config import Base

class StudentSkill(Base):
    __tablename__ = "student_skill"
    student_id: Mapped[int] = mapped_column(Integer, ForeignKey("student_alchemy.student_id"), primary_key=True)
    skill_id: Mapped[int] = mapped_column(Integer, ForeignKey("skill_alchemy.skill_id"), primary_key=True)

    student = relationship("Student", back_populates="skills")
    skill = relationship("Skill" , back_populates="students")