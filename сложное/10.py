import json

def json_serialization_example():
    student_data = {
        "name": "Глазков Александр",
        "age": 19,
        "grades": [4, 5, 4, 5, 5],
        "subjects": ["Математика", "Физика", "Программирование"],
        "is_student": True
    }
    
    json_string = json.dumps(student_data, ensure_ascii=False, indent=2)
    print("Сериализованные данные (JSON строка):")
    print(json_string)

    with open('student.json', 'w', encoding='utf-8') as f:
        json.dump(student_data, f, ensure_ascii=False, indent=2)

    with open('student.json', 'r', encoding='utf-8') as f:
        loaded_data = json.load(f)
    
    print("\nДесериализованные данные (объект Python):")
    print(loaded_data)
json_serialization_example()
