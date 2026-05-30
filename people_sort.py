"""
Сортировка списка людей
"""


def format_name(first_name, last_name, gender):
    """
    Форматирует имя в зависимости от пола
    """
    if gender.upper() == 'M':
        return f"Mr. {first_name} {last_name}"
    elif gender.upper() == 'F':
        return f"Ms. {first_name} {last_name}"
    else:
        return f"{first_name} {last_name}"

def sort_people_by_age(people_data):
    """
    Сортирует список людей по возрасту (по возрастанию)
    При одинаковом возрасте сохраняет порядок ввода
    """
    for person in people_data:
        person[2] = int(person[2])

    return sorted(people_data, key=lambda x: x[2])

if __name__ == '__main__':
    n = int(input())
    people = []
    
    for _ in range(n):

        if len(data) == 4:
            first_name, last_name, age, gender = data
            people.append([first_name, last_name, age, gender])
    

    sorted_people = sort_people_by_age(people)
    

    for person in sorted_people:
        first_name, last_name, age, gender = person
        formatted_name = format_name(first_name, last_name, gender)
        print(formatted_name)