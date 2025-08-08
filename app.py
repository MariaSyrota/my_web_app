from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def validate_user_data(data):
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    phone = data.get('phone', '').strip()

    if not name.isalpha() or len(name) < 3:
        return "Ім'я повинно містити лише літери і бути довше 2 символів."
    if '@' not in email or '.' not in email:
        return "Некоректний email."
    if not phone.isdigit() or len(phone) != 10:
        return "Телефон повинен містити 10 цифр."
    return None

def init_db():
    conn = sqlite3.connect('users.db')
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT,
                    phone TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    success = None

    if request.method == "POST":
        data = {
            'name': request.form.get('name'),
            'email': request.form.get('email'),
            'phone': request.form.get('phone')
        }

        error = validate_user_data(data)
        if error is None:
            conn = sqlite3.connect('users.db')
            cur = conn.cursor()
            cur.execute("INSERT INTO users (name, email, phone) VALUES (?, ?, ?)",
                        (data['name'], data['email'], data['phone']))
            conn.commit()
            conn.close()
            success = "Дані успішно збережено!"

    return render_template("index.html", error=error, success=success)

@app.route("/form", methods=["GET", "POST"])
def form():
    error = None
    success = None

    if request.method == "POST":
        data = {
            'name': request.form.get('name'),
            'email': request.form.get('email'),
            'phone': request.form.get('phone')
        }

        error = validate_user_data(data)
        if error is None:
            conn = sqlite3.connect('users.db')
            cur = conn.cursor()
            cur.execute("INSERT INTO users (name, email, phone) VALUES (?, ?, ?)",
                        (data['name'], data['email'], data['phone']))
            conn.commit()
            conn.close()
            success = "Дані успішно збережено!"

    return render_template("form.html", error=error, success=success)

if __name__ == '__main__':
    app.run(debug=True)
