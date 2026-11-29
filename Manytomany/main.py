from sqlalchemy import select
from db.db_config import engine,Base, sessionlocal
from model.skills import Skill
from model.student import Student
from model.studentskill import StudentSkill

Base.metadata.create_all(engine)
print("Tables are createddd yeeeeee...")


# sql alchemy engine created successfully
# session factory created
# 2026-11-29 23:18:45,948 INFO sqlalchemy.engine.Engine SELECT DATABASE()
# 2026-11-29 23:18:45,948 INFO sqlalchemy.engine.Engine [raw sql] {}
# 2026-11-29 23:18:45,950 INFO sqlalchemy.engine.Engine SELECT @@sql_mode
# 2026-11-29 23:18:45,950 INFO sqlalchemy.engine.Engine [raw sql] {}
# 2026-11-29 23:18:45,951 INFO sqlalchemy.engine.Engine SELECT @@lower_case_table_names
# 2026-11-29 23:18:45,951 INFO sqlalchemy.engine.Engine [raw sql] {}
# 2026-11-29 23:18:45,952 INFO sqlalchemy.engine.Engine BEGIN (implicit)
# 2026-11-29 23:18:45,952 INFO sqlalchemy.engine.Engine DESCRIBE `batch18`.`skill_alchemy`
# 2026-11-29 23:18:45,952 INFO sqlalchemy.engine.Engine [raw sql] {}
# 2026-11-29 23:18:45,957 INFO sqlalchemy.engine.Engine DESCRIBE `batch18`.`student_alchemy`
# 2026-11-29 23:18:45,957 INFO sqlalchemy.engine.Engine [raw sql] {}
# 2026-11-29 23:18:45,958 INFO sqlalchemy.engine.Engine DESCRIBE `batch18`.`student_skill`
# 2026-11-29 23:18:45,959 INFO sqlalchemy.engine.Engine [raw sql] {}
# 2026-11-29 23:18:45,962 INFO sqlalchemy.engine.Engine 
# CREATE TABLE skill_alchemy (
#         skill_id INTEGER NOT NULL AUTO_INCREMENT, 
#         skill_name VARCHAR(50) NOT NULL, 
#         PRIMARY KEY (skill_id)
# )


# 2026-11-29 23:18:45,962 INFO sqlalchemy.engine.Engine [no key 0.00025s] {}
# 2026-11-29 23:18:46,016 INFO sqlalchemy.engine.Engine 
# CREATE TABLE student_alchemy (
#         student_id INTEGER NOT NULL AUTO_INCREMENT, 
#         student_name VARCHAR(100) NOT NULL, 
#         roll_no VARCHAR(50) NOT NULL, 
#         PRIMARY KEY (student_id)
# )


# 2026-11-29 23:18:46,016 INFO sqlalchemy.engine.Engine [no key 0.00032s] {}
# 2026-11-29 23:18:46,046 INFO sqlalchemy.engine.Engine 
# CREATE TABLE student_skill (
#         student_id INTEGER NOT NULL, 
#         skill_id INTEGER NOT NULL, 
#         PRIMARY KEY (student_id, skill_id), 
#         FOREIGN KEY(student_id) REFERENCES student_alchemy (student_id), 
#         FOREIGN KEY(skill_id) REFERENCES skill_alchemy (skill_id)
# )


# 2026-11-29 23:18:46,046 INFO sqlalchemy.engine.Engine [no key 0.00031s] {}
# 2026-11-29 23:18:46,098 INFO sqlalchemy.engine.Engine COMMIT
# Tables are createddd yeeeeee...
# PS D:\INFOBEANS\SQLAlchemy_ORM_TOOL\Manytomany> 





def createstudent():
    session = sessionlocal()
    name = input("Enter student name: ")
    roll_no = input("Enter student roll no: ")
    stu = Student(
        student_name=name,
        roll_no = roll_no
    )

    session.add(stu)
    session.commit()

    print("student will be added")
    print("student ID:", stu.student_id)
    session.close()


def createskill():
    session = sessionlocal()
    name = input("Enter Skill name: ")
    sk = Skill(
        skill_name=name,
    )

    session.add(sk)
    session.commit()

    print("Skill will be added")
    print("Skill ID:", sk.skill_id)
    session.close()    



def add_student_skill():
    session = sessionlocal()
    student_id = int(input("Enter student id: "))
    skill_id = int(input("Enter skill id: "))
    studentwiths = StudentSkill(
        student_id = student_id,
        skill_id = skill_id

    )

    session.add(studentwiths)
    session.commit()

    print("Skill to Student will be added")
    session.close()    


def all_students():
    session = sessionlocal()
    stmt = select(Student)
    students = session.scalars(stmt).all()
    for stu in students:
        print("Id: ",stu.student_id)
        print("Name: ",stu.student_name)
        print("Roll no: ",stu.roll_no)
        print("-------------------------")


def all_skills():
    session = sessionlocal()
    stmt = select(Skill)
    skills = session.scalars(stmt).all()
    for ski in skills:
        print("Id: ",ski.skill_id)
        print("Name: ",ski.skill_name)
        print("-------------------------")



def all_student_skill():
    session = sessionlocal()

    stmt = select(StudentSkill)
    rows = session.scalars(stmt).all()

    for row in rows:

        student = session.get(Student, row.student_id)
        skill = session.get(Skill, row.skill_id)

        print("Student ID:", student.student_id)
        print("Student Name:", student.student_name)
        print("Roll No:", student.roll_no)
        print("Skill:", skill.skill_name)
        print("-------------------------")

    session.close()



while True:
    print("""
1. Add new Student
2. Add new Skill
3. Add Skill to Student
4. See all Student
5. See all skills
6. see all students with skill
""")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            createstudent()

        case 2:
            createskill()    

        case 3:
            add_student_skill() 

        case 4:
            all_students()       

        case 5:
            all_skills()    

        case 6:
            all_student_skill()

        case 7:
            print("Thank youu") 
            break

        case _:
            print("invalid choice.... try again")       