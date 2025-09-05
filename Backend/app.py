from flask import Flask, jsonify, request, send_from_directory, session, redirect, url_for
import mysql.connector
import os
import time
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "your_secret_key_here")  # Needed for session

DB_HOST = os.environ.get("DB_HOST", "db")
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "rootpass")
DB_NAME = os.environ.get("DB_NAME", "authapp")

def get_conn():
    return mysql.connector.connect(
        host=DB_HOST, user=DB_USER, password=DB_PASSWORD, database=DB_NAME
    )

def wait_for_db(max_attempts=30, delay=2):
    last_err = None
    for i in range(1, max_attempts + 1):
        try:
            conn = get_conn()
            conn.close()
            print(f"[startup] DB is ready (attempt {i})")
            return
        except Exception as e:
            last_err = e
            print(f"[startup] DB not ready (attempt {i}/{max_attempts}): {e}")
            time.sleep(delay)
    raise RuntimeError(f"DB not reachable: {last_err}")

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

wait_for_db()
init_db()

# Serve static frontend files at root URL (assumes nginx or separate static server recommended)
FRONTEND_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend')

@app.route('/')
def index():
    return send_from_directory(FRONTEND_FOLDER, 'index.html')

@app.route('/signup')
def signup_page():
    return send_from_directory(FRONTEND_FOLDER, 'index.html')

@app.route('/login')
def login_page():
    return send_from_directory(FRONTEND_FOLDER, 'index.html')

# API routes for signup/login

@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.form or request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    hashed_password = generate_password_hash(password)

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = %s', (username,))
    if cursor.fetchone():
        cursor.close()
        conn.close()
        return jsonify({"error": "User already exists"}), 409

    cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)', (username, hashed_password))
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "User registered successfully"}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.form or request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute('SELECT password FROM users WHERE username=%s', (username,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    if row and check_password_hash(row[0], password):
        session['loggedin'] = True
        session['username'] = username
        return jsonify({"message": f"Welcome {username}!"})
    else:
        return jsonify({"error": "Invalid username or password"}), 401

@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({"message": "Logged out"})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
