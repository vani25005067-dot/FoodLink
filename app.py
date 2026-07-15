import sqlite3
import os
from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "foodlink123"

print("Database Path:", os.path.abspath("foodlink.db"))

# ---------------- HOME ---------------- #

@app.route('/')
def home():
    return render_template('home.html')


# ---------------- REGISTER ---------------- #

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        phone = request.form['phone']
        address = request.form['address']
        user_type = request.form['user_type']

        conn = sqlite3.connect('foodlink.db')
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO users
        (name,email,password,phone,address,user_type)
        VALUES (?,?,?,?,?,?)
        """,
        (name,email,password,phone,address,user_type))

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')


# ---------------- LOGIN ---------------- #

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('foodlink.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email,password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            session['user_id'] = user[0]
            session['user_name'] = user[1]

            return redirect('/dashboard')

        else:
            return "Invalid Email or Password"

    return render_template('login.html')


# ---------------- DASHBOARD ---------------- #

@app.route('/dashboard')
def dashboard():

    if 'user_id' not in session:
        return redirect('/login')

    return render_template(
        'dashboard.html',
        name=session['user_name']
    )


# ---------------- DONATE ---------------- #

@app.route('/donate', methods=['GET','POST'])
def donate():

    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':

        food_name = request.form['food_name']
        quantity = request.form['quantity']
        location = request.form['location']

        conn = sqlite3.connect('foodlink.db')
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO donations
            (food_name,quantity,location,status)
            VALUES (?,?,?,?)
            """,
            (food_name,quantity,location,"Available")
        )

        conn.commit()
        conn.close()

        return redirect('/donations')

    return render_template('donate.html')


# ---------------- DONATIONS ---------------- #

@app.route('/donations')
def donations():

    search = request.args.get('search')

    conn = sqlite3.connect('foodlink.db')
    cursor = conn.cursor()

    if search:

        cursor.execute(

            """
            SELECT id,food_name,quantity,location,status
            FROM donations
            WHERE food_name LIKE ?
            """,

            ('%' + search + '%',)

        )

    else:

        cursor.execute(

            """
            SELECT id,food_name,quantity,location,status
            FROM donations
            """

        )

    data = cursor.fetchall()

    conn.close()

    return render_template(
        "donations.html",
        donations=data
    )


# ---------------- CLAIM ---------------- #

@app.route('/claim/<int:id>')
def claim(id):

    conn = sqlite3.connect('foodlink.db')
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE donations SET status='Claimed' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/donations')


# ---------------- PROFILE ---------------- #

@app.route('/profile')
def profile():

    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect('foodlink.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE id=?",
        (session['user_id'],)
    )

    user = cursor.fetchone()

    conn.close()

    return render_template(
        "profile.html",
        user=user
    )


# ---------------- ADMIN ---------------- #

@app.route('/admin')
def admin():

    conn = sqlite3.connect('foodlink.db')
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM donations")
    total_donations = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM donations WHERE status='Available'"
    )
    available = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM donations WHERE status='Claimed'"
    )
    claimed = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "admin.html",
        total_users=total_users,
        total_donations=total_donations,
        available=available,
        claimed=claimed
    )


# ---------------- LOGOUT ---------------- #

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


# ---------------- USERS ---------------- #

@app.route('/users')
def users():

    conn = sqlite3.connect('foodlink.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    data = cursor.fetchall()

    conn.close()

    return str(data)


# ---------------- RUN ---------------- #

if __name__ == "__main__":
    app.run(debug=True)