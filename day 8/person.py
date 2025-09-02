from flask import Flask, jsonify, request
from db_operations import PersonOperations as PersonOprs, Person

people = PersonOprs()
people.create_database()
people.create_table()

app = Flask(__name__)

@app.route('/persons', methods=['POST'])
def person_create():
    body = request.get_json()
    new_person = Person(body['name'], body['gender'], body['age'], body['location'])
    print(new_person)
    id = people.insert_row(new_person)
    person = people.search_row(id)
    person_dict = {
        'id': person[0],
        'name': person[1],
        'gender': person[2],
        'age': person[3],
        'location': person[4]
    }
    return jsonify(person_dict)

@app.route('/persons/<id>', methods=['GET'])
def person_read_by_id(id):
    person = people.search_row(id)
    if person is None:
        return jsonify({'message': 'Person not found'})
    person_dict = {
        'id': person[0],
        'name': person[1],
        'gender': person[2],
        'age': person[3],
        'location': person[4]
    }
    return jsonify(person_dict)

@app.route('/persons', methods=['GET'])
def person_read_all():
    persons_list = people.list_all_rows()
    persons_dict = []
    for person in persons_list:
        persons_dict.append({
            'id': person[0],
            'name': person[1],
            'gender': person[2],
            'age': person[3],
            'location': person[4]
        })
    return jsonify(persons_dict)

@app.route('/persons/<id>', methods=['PUT'])
def person_update(id):
    body = request.get_json()
    existing_person = people.search_row(id)
    if not existing_person:
        return jsonify({'message': 'Person not found'})

    updated_person_data = [
        body['name'],
        body['gender'],
        body['age'],
        body['location'],
        id
    ]
    people.update_row(tuple(updated_person_data))

    person = people.search_row(id)
    person_dict = {
        'id': person[0],
        'name': person[1],
        'gender': person[2],
        'age': person[3],
        'location': person[4]
    }
    return jsonify(person_dict)

@app.route('/persons/<id>', methods=['DELETE'])
def person_delete(id):
    existing_person = people.search_row(id)
    if not existing_person:
        return jsonify({'message': 'Person not found', 'is_error': 1})
    people.delete_row(id)
    return jsonify({'message': 'Person is deleted', 'is_error': 0})

app.run(debug=True)
