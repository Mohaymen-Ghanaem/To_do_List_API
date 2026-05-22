#To-Do list API
from flask import Flask, jsonify, request

app = Flask(__name__)
#Intial to do items
to_do_items = [
    {'id': 1, 'name': 'Buy groceries'},
    {'id': 2, 'name': 'Decorate living room'}
]
@app.route('/to_do_items', methods=['GET'])
def get_to_do_items():
    return jsonify(to_do_items), 200
@app.route('/to_do_items', methods=['POST'])
def add_to_do_item():
    new_to_do = request.get_json()
    new_to_do['id'] = len(to_do_items) + 1
    to_do_items.append(new_to_do)
    return jsonify(to_do_items), 201
@app.route('/to_do_items/<int:to_do_id>', methods=['GET'])
def get_to_do_item(to_do_id):
    to_do = next((to_do for to_do in to_do_items if to_do['id'] == to_do_id), None)
    if to_do:
        return jsonify(to_do), 200
    return jsonify({'error': 'To-Do not found'}), 404
@app.route('/to_do_items', methods=['PUT'])
def update_to_do_item(to_do_id):
    updated_to_do = request.get_json()
    for to_do in to_do_items:
        if to_do['id'] == to_do_id:
            to_do.update(updated_to_do)
            return jsonify(to_do), 200
    return jsonify({'error': 'To-Do not found'}), 404
@app.route('/to_do_items', methods=['DELETE'])
def delete_to_do_item(to_do_id):
    global to_do_items
    to_do = next((to_do for to_do in to_do_items if to_do['id'] == to_do_id), None)
    if to_do:
        to_do_items = [to_do for to_do in to_do_items if to_do['id'] != to_do_id]
        return jsonify({'message': 'Item deleted'}), 200
    else:
        return jsonify({'error': 'To-Do not found'}), 404
if __name__ == '__main__':
    app.run(debug=True)