from flask import Flask, request, jsonify
from datetime import datetime
import uuid

app = Flask(__name__)

todos = []

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    
    if not data['title'].strip():
        return jsonify({'error': 'Title cannot be empty'}), 400
    
    todo = {
        'id': str(uuid.uuid4()),
        'title': data['title'].strip(),
        'completed': False,
        'created_at': datetime.now().isoformat()
    }
    
    todos.append(todo)
    return jsonify(todo), 201

@app.route('/todos/<todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    
    for i, todo in enumerate(todos):
        if todo['id'] == todo_id:
            deleted_todo = todos.pop(i)
            return jsonify(deleted_todo)
    
    return jsonify({'error': 'Todo not found'}), 404

@app.route('/todos/<todo_id>', methods=['PUT'])
def update_todo(todo_id):
    global todos
    
    data = request.get_json()
    
    for todo in todos:
        if todo['id'] == todo_id:
            if 'title' in data:
                if not data['title'].strip():
                    return jsonify({'error': 'Title cannot be empty'}), 400
                todo['title'] = data['title'].strip()
            
            if 'completed' in data:
                todo['completed'] = bool(data['completed'])
            
            todo['updated_at'] = datetime.now().isoformat()
            return jsonify(todo)
    
    return jsonify({'error': 'Todo not found'}), 404

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)