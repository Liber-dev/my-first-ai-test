from itertools import count

from flask import Flask, jsonify, request

app = Flask(__name__)

todos = {}
todo_ids = count(1)


@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify({"todos": list(todos.values())})


@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.get_json()
    todo_id = next(todo_ids)
    todo = {"id": todo_id, "title": data["title"], "done": False}
    todos[todo_id] = todo
    return jsonify(todo), 201


@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    if todos.pop(todo_id, None) is None:
        return jsonify({"error": "Todo not found"}), 404
    return '', 204


if __name__ == '__main__':
    app.run(debug=True)
