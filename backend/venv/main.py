from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import date, datetime

app = FastAPI()

# ---------------- CORS ----------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- Home API ----------------

@app.get("/")
def home():
    return {"message": "Backend is running"}

# ---------------- Test API ----------------

@app.get("/test")
def test():
    return {"message": "API working"}

# ---------------- Login API ----------------

@app.post("/login")
def login(data: dict):

    email = data.get("email")
    password = data.get("password")

    if email == "admin@gmail.com" and password == "1234":
        return {"message": "Login success"}

    return {"message": "Invalid login"}

# ---------------- Attendance ----------------

attendance_list = []

@app.post("/attendance")
def mark_attendance(data: dict):

    attendance = {
        "name": data.get("name"),
        "date": str(date.today()),
        "check_in": datetime.now().strftime("%H:%M:%S")
    }

    attendance_list.append(attendance)

    return {
        "message": "Attendance marked successfully",
        "data": attendance
    }

# ---------------- View Attendance ----------------

@app.get("/attendance")
def get_attendance():

    return attendance_list

# ---------------- Leave Management ----------------

leave_list = []

@app.post("/leave")
def apply_leave(data: dict):

    leave = {
        "name": data.get("name"),
        "reason": data.get("reason"),
        "from_date": data.get("from_date"),
        "to_date": data.get("to_date"),
        "status": "Pending"
    }

    leave_list.append(leave)

    return {
        "message": "Leave Applied Successfully",
        "data": leave
    }

@app.get("/leave")
def get_leave():
    return leave_list