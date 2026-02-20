import json

def save_students(student_list):
    with open('students.json', 'w') as file:
        json.dump(student_list, file)
    

def load_students():
    try:
        with open('students.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

    
students = [
{"name": "Riya", "grade": "A", "age": 20},
{"name": "John", "grade": "B", "age": 21}
]
save_students(students)
print(load_students())
