from flask import render_template, request, redirect, url_for, session
import uuid
from webapp import app
from webapp.forms.app_form import TaskForm
from flask_login import login_required

@login_required
def get_tasks():
    if 'tasks' not in session:
        session['tasks'] = {'todo': [], 'in_progress': [], 'completed': []}
    return session['tasks']

@app.route('/')
@login_required
def index():
    form=TaskForm()
    tasks = get_tasks()
    return render_template('main_templates/index.html', tasks=tasks,form=form)

@app.route('/add_task', methods=['POST'])
@login_required
def add_task():
    form=TaskForm()
    task_name = form.taskName.data

    if form.validate_on_submit():
        task_id = str(uuid.uuid4())  # Generate unique ID for task
        task = {'id': task_id, 'name': task_name}
        tasks = get_tasks()
        tasks['todo'].append(task)
        session.modified = True
    return redirect(url_for('index'))

@app.route('/move_task/<task_id>/<new_status>')
@login_required
def move_task(task_id, new_status):
    tasks = get_tasks()
    for status in tasks:
        task = next((t for t in tasks[status] if t['id'] == task_id), None)
        if task:
            tasks[status].remove(task)
            tasks[new_status].append(task)
            session.modified = True
            break

    return redirect(url_for('index'))

@app.route('/delete_task/<task_id>')
@login_required
def delete_task(task_id):
    tasks = get_tasks()
    for status in tasks:
        task = next((t for t in tasks[status] if t['id'] == task_id), None)
        if task:
            tasks[status].remove(task)
            session.modified = True
            break

    return redirect(url_for('index'))