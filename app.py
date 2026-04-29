from flask import Flask, render_template, request

app = Flask(__name__)

students = []

@app.route('/')
def home():
    return render_template("index.html", students=students)

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    course = request.form['course']
    students.append({'name':name,'course':course})
    return render_template("index.html", students=students)

app.run(host='0.0.0.0', port=5000)