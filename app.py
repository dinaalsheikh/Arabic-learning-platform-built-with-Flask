
import sqlite3

from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)


app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        return redirect("/login")
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    massege = ""
    messege2 =""
    if request.method == "POST":
        name = request.form.get("name")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        age = request.form.get("age")

        if not name or not password or not confirm_password:
            massege = "this field is required"

        if not confirm_password == password:
            messege2 ="password confirm is not same"

        hashpass = generate_password_hash(request.form.get("password"))


        # Connect to database
        conn = sqlite3.connect("students.db")
        conn.row_factory = sqlite3.Row
        db = conn.cursor()

        db.execute("INSERT INTO student (name, hash_pass, age) VALUES(?, ?, ?)", (name, hashpass, age))
        conn.commit()

        i = db.execute("SELECT id FROM student WHERE name = ? ", (name,)).fetchone()
        conn.close()

        session["user_id"] = i["id"]
        return render_template("courses.html")

    return render_template("register.html", massege=massege, messege2=messege2)




@app.route("/login", methods=["GET", "POST"])
def login():
    massege = ""
    massege2 = ""
    massege3 = ""

    if request.method == "POST":
        name = request.form.get("name")
        password = request.form.get("password")

        if not name or not password:
            massege = "this field is required"
        else:
            conn = sqlite3.connect("students.db")
            conn.row_factory = sqlite3.Row
            db = conn.cursor()

            st_name = db.execute("SELECT * FROM student WHERE name = ?", (name,)).fetchone()
            conn.close()

            if st_name is None:
                massege2 = "User not found"
            elif not check_password_hash(st_name["hash_pass"], password):
                massege3 = "The password is incorrect"
            else:
                session["user_id"] = st_name["id"]
                return render_template("courses.html")


    return render_template("login.html", massege=massege, massege2=massege2, massege3=massege3)



@app.route("/all_courses")
def all_courses():
    return render_template("/courses.html")


@app.route("/courses/<id>", methods=["GET", "POST"])
def courses(id):

    if id == "grammar":
        return render_template("grammar.html")

    if id == "alpha":
        return render_template("alpha.html")


    if id == "listen":
        return render_template("listen.html")


    return render_template("courses.html")





@app.route("/pricing", methods=["GET", "POST"])
def pricing():
    st_id = session.get('user_id')
    if request.method == "POST":
        if st_id is None:
            return redirect("/login")
        else:

            conn = sqlite3.connect("students.db")
            conn.row_factory = sqlite3.Row
            db = conn.cursor()

            db.execute('UPDATE student SET purchased = ? WHERE id = ?', (True, st_id))
            conn.commit()
            conn.close()
            return redirect("/my_courses")


    return render_template("pricing.html")


@app.route("/my_courses")
def my_courses():
    st_id = session.get('user_id')

    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    db = conn.cursor()

    st_s = db.execute("SELECT purchased, name FROM student WHERE id = ?", (st_id,)).fetchone()
    conn.close()

    Purchase = st_s[0] if st_s else 0
    name = st_s[1] if st_s else "None"

    if Purchase == 1:
        return render_template("my_courses.html", name=name)
    else:
        return render_template("close_courses.html", name=name)



@app.route("/logout")
def logout():

    session.clear()

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)
