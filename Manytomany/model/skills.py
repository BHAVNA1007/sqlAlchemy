# from sqlalchemy import String, Integer, ForeignKey

# from sqlalchemy.orm import Mapped, mapped_column, relationship

# from db.db_config import Base

# class Skill(Base):
#     __tablename__ ="skill_alchemy"
#     skill_id: Mapped[int] = mapped_column(Integer, primary_key= True)
#     skill_name: Mapped[str] = mapped_column(String(50), nullable=False)

#     students = relationship("student_skill", back_populates="skill")



from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.db_config import Base

class Skill(Base):
    __tablename__ = "skill_alchemy"
    skill_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    skill_name: Mapped[str] = mapped_column(String(50), nullable=False)

    students = relationship("StudentSkill", back_populates="skill")