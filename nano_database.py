from flask import Flask, render_template, request, redirect
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    host="localhost",
    database="onedrive_db",
    user="postgres",
    password="rovpro16",
    port=5432
)

# HOME - SHOW FILES
@app.route('/')
def index():
    cur = conn.cursor()
    cur.execute("SELECT * FROM files")
    files = cur.fetchall()
    return render_template("index.html", files=files)

# UPLOAD FILE
@app.route('/upload', methods=['POST'])
def upload():
    cur = conn.cursor()

    filename = request.form['filename']
    file_url = "https://storage.example.com/" + filename

    cur.execute(
        "INSERT INTO files (filename, file_url) VALUES (%s, %s)",
        (filename, file_url)
    )

    conn.commit()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)