
from flask import Flask, render_template, request, redirect, send_file
import json, os, base64, random, time, csv
import numpy as np
import cv2
import face_recognition
from cryptography.fernet import Fernet

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

def data_path(filename):
    return os.path.join(DATA_DIR, filename)

key = b'kY0QpHh7u1j3m8L2s9vWqXzA1B2C3D4E5F6G7H8I9J0='
cipher = Fernet(key)

def load_json(path):
    if not os.path.exists(path): return {}
    return json.load(open(path))

def save_json(path,data):
    json.dump(data, open(path,"w"), indent=4)

@app.route("/")
def dashboard(): return render_template("dashboard.html")

@app.route("/register")
def register(): return render_template("register.html")

@app.route("/attendance")
def attendance(): return render_template("attendance.html")

@app.route("/face")
def face(): return render_template("face_capture.html")

@app.route("/generate_password", methods=["POST"])
def gen():
    sid=request.form["student_id"]
    data=load_json(data_path("students.json"))
    if sid in data:
        return render_template("register.html", error="Already exists")
    pwd=str(random.randint(100000,999999))
    data[sid]={"password":pwd,"face":"","last_attendance":0}
    save_json(data_path("students.json"),data)
    return render_template("register.html", student_id=sid,password=pwd,show_popup=True)

@app.route("/save_face/<sid>", methods=["POST"])
def save_face(sid):
    img=request.json["image"]
    frame=cv2.imdecode(np.frombuffer(base64.b64decode(img.split(",")[1]),np.uint8),cv2.IMREAD_COLOR)
    enc=face_recognition.face_encodings(frame)
    if not enc: return {"message":"No face"}
    data=load_json(data_path("students.json"))
    data[sid]["face"]=cipher.encrypt(enc[0].tobytes()).decode()
    save_json(data_path("students.json"),data)
    return {"message":"Face saved"}

@app.route("/match_face", methods=["POST"])
def match():
    req=request.json
    sid=req["student_id"]; pwd=req["password"]; img=req["image"]
    data=load_json(data_path("students.json"))
    if sid not in data: return {"message":"Invalid ID"}
    user=data[sid]
    if user["password"]!=pwd: return {"message":"Wrong password"}
    if time.time()-user["last_attendance"]<21600:
        return {"message":"Attendance already marked"}
    frame=cv2.imdecode(np.frombuffer(base64.b64decode(img.split(",")[1]),np.uint8),cv2.IMREAD_COLOR)
    enc=face_recognition.face_encodings(frame)
    if not enc: return {"message":"No face"}
    stored=np.frombuffer(cipher.decrypt(user["face"].encode()),dtype=np.float64)
    if face_recognition.face_distance([stored],enc[0])[0] < 0.45:
        user["last_attendance"]=time.time()
        data[sid]=user
        save_json(data_path("students.json"),data)
        with open(data_path("attendance.csv"),"a",newline="") as f:
            csv.writer(f).writerow([sid,time.strftime("%Y-%m-%d %H:%M:%S")])
        return {"message":f"Attendance marked for {sid}"}
    return {"message":"Face mismatch"}

# ADMIN REGISTER (FIXED)
@app.route("/admin_register", methods=["GET","POST"])
def admin_register():
    if request.method=="POST":
        admins=load_json(data_path("admin.json"))
        username=request.form["username"]
        password=request.form["password"]
        admins[username]={"password":password}
        save_json(data_path("admin.json"),admins)
        return redirect("/admin_login")
    return render_template("admin_register.html")

# ADMIN LOGIN (WORKS ONLY AFTER REGISTER)
@app.route("/admin_login", methods=["GET","POST"])
def admin_login():
    if request.method=="POST":
        admins=load_json(data_path("admin.json"))
        u=request.form["username"]; p=request.form["password"]
        if u in admins and admins[u]["password"]==p:
            return redirect("/admin_dashboard")
        return render_template("admin_login.html", error="Invalid credentials")
    return render_template("admin_login.html")

@app.route("/admin_dashboard")
def admin_dash():
    data=load_json(data_path("students.json"))
    total=len(data)
    try: rec=len(open(data_path("attendance.csv")).readlines())
    except: rec=0
    return render_template("admin_dashboard.html", total_students=total,total_records=rec)

@app.route("/download")
def download():
    return send_file(data_path("attendance.csv"), as_attachment=True)

if __name__=="__main__":
    app.run(debug=True)
