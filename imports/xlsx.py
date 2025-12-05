import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

import openpyxl
from database.db import StructureDivision, Employee, Post

wb = openpyxl.load_workbook('C:/session_chmpion/session 1/imports/Орг.структура.xlsx')

info = wb["TDSheet"]

deps = []
def add_departament(): 

    for i in range(8,179):
        if info[f"A{i}"].value[0].isdigit():
            name_dep = info[f"A{i}"].value.split(".")
            if name_dep[-1].strip() not in deps:
                deps.append(name_dep[-1].strip())

    for dep in deps:
        StructureDivision.create(name=dep, description="",director=None)

posts = []
def add_post():

    for i in range(8,179):
        if not info[f"A{i}"].value[0].isdigit():
            name_post = info[f"A{i}"].value.split(".")
            if name_post[-1].strip() not in posts:
                posts.append(name_post[-1].strip())

    for post in posts:
        Post.create(name=post)

employees = []
def add_employee():

    for i in range(8,179):
        dep = info[f"A{i}"].value if info[f"B{i}"].value == None else None
        if info[f"B{i}"].value != None:
            first_name, last_name, middle_name = info[f"A{i}"].value.split(" ")
            birthday = info[f"C{i}"].value
            phone_number = info[f"D{i}"].value
            office = info[f"E{i}"].value
            email = info[f"F{i}"].value
            
            post = Post.get(Post.name == posts[i-8])
            Employee.create(first_name=first_name,
                            last_name=last_name,
                            middle_name=middle_name,
                            structural_division=...,
                            work_phone_number=phone_number,
                            office=office,
                            email=email,
                            post=post,
                            happy_birthday=birthday)
        