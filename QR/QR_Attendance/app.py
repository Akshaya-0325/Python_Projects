from flask import Flask,render_template,request
import sqlite3
import qrcode
import os
from datetime import datetime
import uuid


app=Flask(__name__)

qr_folder='static/qr_codes'
os.makedirs(qr_folder,exist_ok=True)

# Database connection
def get_db():
    return sqlite3.connect("attendance.db")


# Create table
with get_db() as conn:
    conn.execute(
        '''CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT,
        roll_no TEXT,
        timestamp TEXT)'''
    )


@app.route("/",methods=["GET"])
def generate_qr():
    session_id=str(uuid.uuid4())
    qr=qrcode.make(f"http://127.0.0.1:5000/mark/{session_id}")
    qr_path=f"{qr_folder}/{session_id}.png"
    qr.save(qr_path)
    qr_url=f"/static/qr_codes/{session_id}.png"
    return render_template('generate_qr.html',qr_path=qr_url)


@app.route("/mark/<session_id>",methods=["GET","POST"])
def mark(session_id):
    if request.method=="POST":
        name=request.form.get("name")
        roll=request.form.get("roll")
        with get_db() as conn:
            conn.execute('''
          INSERT INTO attendance (student_name,roll_no,timestamp) VALUES (?,?,?)''',(name,roll,datetime.now()))
        return "Attendance marked successfully"
    return render_template("mark.html")


if __name__=="__main__":
    app.run(debug=True)
