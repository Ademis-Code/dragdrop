from flask import render_template, request, jsonify, session
from flask_login import login_required
from webapp.forms.app_form import TaskForm
from webapp import app
import uuid

INITIAL_BOARD = {
    'todo': [
        {'id': str(uuid.uuid4()), 'title': 'Task 1: Selesaikan Proyek Kanban', 'description': 'Buat implementasi Flask+Bootstrap+AJAX.'},
    ],
    'in_progress': [
        {'id': str(uuid.uuid4()), 'title': 'Task 2: Desain Tampilan', 'description': 'Pastikan responsif dengan Bootstrap.'},
    ],
    'done': []
}

@app.route('/')
@login_required
def index():
    form = TaskForm()
    if 'board' not in session:
        session['board'] = INITIAL_BOARD
    return render_template('main_templates/index.html', board=session['board'], form=form)

@app.route('/add_task', methods=['POST'])
@login_required
def add_task():
    form = TaskForm()
    title = form.title.data
    description = form.description.data
    if form.validate_on_submit():
        if 'board' in session:
            new_task = {
                'id': str(uuid.uuid4()),
                'title': title,
                'description': description
            }
            session['board']['todo'].append(new_task)
            session.modified = True 
            return jsonify({'success': True, 'task': new_task, 'status_col': 'todo'}), 200
    return jsonify({'success': False, 'message': 'Gagal menambahkan task (Session error).'}), 400

@app.route('/update_task_status', methods=['POST'])
@login_required
def update_task_status():
    task_id = request.form.get('task_id')
    new_status = request.form.get('new_status')
    if not task_id or new_status not in session['board']:
        return jsonify({'success': False, 'message': 'Data tidak valid'}), 400
    board = session['board']
    found = False
    for status, tasks in board.items():
        for i, task in enumerate(tasks):
            if task['id'] == task_id:
                moved_task = board[status].pop(i)
                board[new_status].append(moved_task)
                found = True
                break
        if found:
            break
    if found:
        session.modified = True
        return jsonify({'success': True}), 200
    return jsonify({'success': False, 'message': 'Task tidak ditemukan'}), 404

@app.route('/delete_task/<task_id>', methods=['POST'])
@login_required
def delete_task(task_id):
    if 'board' not in session:
        return jsonify({'success': False, 'message': 'Board tidak ditemukan'}), 404
    board = session['board']
    found = False
    for status, tasks in board.items():
        for i, task in enumerate(tasks):
            if task['id'] == task_id:
                board[status].pop(i)
                found = True
                break
        if found:
            break  
    if found:
        session.modified = True
        return jsonify({'success': True}), 200
    return jsonify({'success': False, 'message': 'Task tidak ditemukan'}), 404