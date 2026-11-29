print("welcome to layerd alchemy app")

from db.db_config import engine, Base

from model.employee import Employee

Base.metadata.create_all(engine)

print("Employeelayerd table created in database")