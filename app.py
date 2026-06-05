from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Basic in-memory list to store tasks
todos = [
    {"id": 1, "title": "Run Docker Compose", "completed": False},
    {"id": 2, "title": "Upload to GitHub", "completed": False}
]

@app.route('/')
def index():
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    if title:
        new_id = max([t['id'] for t in todos], default=0) + 1
        todos.append({"id": new_id, "title": title, "completed": False})
    return redirect(url_for('index'))

@app.route('/toggle/<int:todo_id>')
def toggle(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = not todo['completed']
            break
    return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>')
def delete(todo_id):
    global todos
    todos = [t for t in todos if t['id'] != todo_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Host 0.0.0.0 ensures it is accessible outside the container
    app.run(host='0.0.0.0', port=5000)
