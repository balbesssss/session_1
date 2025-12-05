from peewee import *
from pymysql import MySQLError
import pymysql


DB_HOST     = 'localhost'
DB_PORT     = 3306
DB_USERNAME = 'root'
DB_PASSWORD = 'root'
DB_NAME     = 'db'

db = MySQLDatabase('db', user='root', password='root', host='localhost', port=3306)

class BaseModel(Model):
    class Meta:
        database = db

class Post(BaseModel):
    id = AutoField()
    name = TextField()

class StructureDivision(BaseModel):
    id = AutoField()
    name = TextField()
    description = TextField(null=True)
    director = ForeignKeyField("self",null=True)

class Employee(BaseModel):
    id = AutoField()
    first_name = TextField()
    last_name = TextField()
    middle_name = TextField()
    structural_division = ForeignKeyField(StructureDivision)
    post = ForeignKeyField(Post)
    work_phone_number = TextField()
    personal_phone_number = TextField(null=True)
    office = TextField()
    email = TextField()
    happy_birthday = DateField()
    manager = ForeignKeyField('self',null=True)
    assistant = ForeignKeyField('self',null=True)
    # calendare_study = ForeignKeyField(CalendareStudy)
    # calendare_empty = ForeignKeyField(CalendareEmpty)
    # calendare_freeday = ForeignKeyField(CalendareFreeDay)
    other_information = TextField(null=True)

class EventType(BaseModel):
    id = AutoField()
    name = TextField()

class Event(BaseModel):
    id = AutoField()
    name = TextField()
    type_event = ForeignKeyField(EventType)
    status = TextField()
    start_date = DateTimeField()
    end_date = DateTimeField()
    responsible_face = ForeignKeyField(Employee)
    description = TextField()

class MaterialStatus(BaseModel):
    id = AutoField()
    name = TextField()

class MaretialType(BaseModel):
    id = AutoField()
    name = TextField()

class MaterialArea(BaseModel):
    id = AutoField()
    name = TextField()

class MaterialCard(BaseModel):
    id = AutoField()
    name = TextField()
    date_statement = DateField()
    date_editing = DateField()
    status = ForeignKeyField(MaterialStatus)
    type = ForeignKeyField(MaretialType)
    area = ForeignKeyField(MaterialArea)
    author = ForeignKeyField(Employee)

class LibraryCorpData(BaseModel):
    id = AutoField()
    material = ForeignKeyField(MaterialCard)
    event = ForeignKeyField(Event)

class CandidatActivity(BaseModel):
    id = AutoField()
    name = TextField()

class Candidate(BaseModel):
    id = AutoField()
    first_name = TextField()
    last_name = TextField()
    middle_name = TextField()
    age = IntegerField()
    email = CharField()
    phone = CharField()
    activity = ForeignKeyField(CandidatActivity)
    
class LibraryCandidateResumes(BaseModel):
    id = AutoField()
    user = ForeignKeyField(Candidate)
    activity = ForeignKeyField(CandidatActivity)
    date_come = DateField()
    file_path = CharField()

class CalendareStudy(BaseModel):
    id = AutoField()
    event = ForeignKeyField(EventType)
    description = TextField()
    start_study = DateField()
    end_study = DateField()

class CalendareEmpty(BaseModel):
    id = AutoField()
    user = ForeignKeyField(Employee)
    empty_day = DateField()
    why = TextField()
    substitute = ForeignKeyField(Employee)
    
class CalendareFreeDay(BaseModel):
    id = AutoField()
    start_freeday = DateField()
    end_freeday = DateField()

class Branch(BaseModel):
    id = AutoField()
    name = TextField()

class TerritorialAdministration(BaseModel):
    id = AutoField()
    name = TextField()

class EmployeeDirectory(BaseModel):
    id = AutoField()
    employee = ForeignKeyField(Employee)
    branch = ForeignKeyField(Branch)
    territorial_administrations = ForeignKeyField(TerritorialAdministration)

class EmployeeCard(BaseModel):
    id = AutoField()
    user = ForeignKeyField(Employee)
    link_friend_employee = ForeignKeyField(Employee)

def init_database():
    try:
        connection = pymysql.connect(
            host=DB_HOST,
            user=DB_USERNAME, 
            password=DB_PASSWORD 
        )

        with connection.cursor() as cursor:
            cursor.execute(f'CREATE DATABASE IF NOT EXISTS {DB_NAME}')

        print(f'Database {DB_NAME} is initialized!')
    except MySQLError as e:
        print(f"Error creating database: {e}")
    finally:
        connection.close()

init_database()
db.connect()
all_models = [
    Post, StructureDivision, Employee, EventType, Event, MaterialStatus, MaretialType, 
    MaterialArea, MaterialCard, LibraryCorpData, CandidatActivity, Candidate, 
    LibraryCandidateResumes, CalendareStudy, CalendareEmpty, CalendareFreeDay, Branch, 
    TerritorialAdministration, EmployeeDirectory, EmployeeCard]
db.create_tables(all_models)
