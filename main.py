from fastapi import FastAPI, Request 

from typing import List 

import pymysql 

from pydantic import BaseModel 

 

app = FastAPI() 

 

# ----- กำหนดค่าการเชื่อมต่อ MySQL ----- 

DB_HOST = "127.0.0.1" 

DB_PORT = 3306 

DB_USER = "root" 

DB_PASS = "password" 

DB_NAME = "mydb1" 

 

def get_conn(): 

    return pymysql.connect( 

        host=DB_HOST, 

        port=DB_PORT, 

        user=DB_USER, 

        password=DB_PASS, 

        db=DB_NAME, 

        charset="utf8mb4", 

        cursorclass=pymysql.cursors.DictCursor 

    ) 

 

# ----- สร้าง Model สำหรับ response ----- 

class Student(BaseModel): 

    student_id: str 

    first_name: str 

    last_name: str 

    faculty: str 

    phone_number: str 

 

# API แรก: hello world 

@app.get("/") 

def read_root(): 

    return {"message": "Hello from FastAPI!"} 

 

# API ที่มีพารามิเตอร์ 

@app.get("/hello") 

def hello(request: Request): 

    client_ip = request.headers.get("x-real-ip") 

    return {"message": f"Hello, your IP is {client_ip}"} 

 

 

# ----- API ใหม่: list ข้อมูลนักศึกษา ----- 

@app.get("/liststudent", response_model=List[Student]) 

def list_students(): 

    conn = get_conn() 

    try: 

        with conn.cursor() as cur: 

            cur.execute("SELECT student_id, first_name, last_name, faculty, phone_number FROM students;") 

            rows = cur.fetchall() 

            return rows 

    finally: 

        conn.close() 