"""
Форматирование номера телефона
"""

import re

def format_phone_number(phone):
    """
    Форматирует номер телефона в стандартный формат: +7 (xxx) xxx-xx-xx
    """

    digits = re.sub(r'\D', '', phone)
    

    if len(digits) == 11:
        if digits[0] == '8' or digits[0] == '7':

            number = digits[1:]
        elif digits[0] == '0':

            number = digits[1:]
        else:
            number = digits[1:] 
    elif len(digits) == 10:

        number = digits
    else:
        raise ValueError(f"Некорректная длина номера: {len(digits)}")
    

    if len(number) != 10:
        raise ValueError(f"Номер должен содержать 10 цифр, получено {len(number)}")
    

    formatted = f"+7 ({number[:3]}) {number[3:6]}-{number[6:8]}-{number[8:10]}"
    return formatted

def sort_phone_numbers(phone_list):
    """
    Сортирует номера телефонов по возрастанию
    """

    def extract_digits(phone):
        return int(re.sub(r'\D', '', phone))
    
    return sorted(phone_list, key=extract_digits)

if __name__ == '__main__':
    n = int(input())
    phones = []
    
    for _ in range(n):
        phones.append(input().strip())
    

    sorted_phones = sort_phone_numbers(phones)
    

    for phone in sorted_phones:
        try:
            formatted = format_phone_number(phone)
            print(formatted)
        except ValueError as e:
            print(f"Ошибка для номера {phone}: {e}")