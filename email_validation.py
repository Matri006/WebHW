"""
Валидация адресов электронной почты
"""

import re

def fun(email):
    """
    Проверяет корректность адреса электронной почты
    
    Правила:
    - Формат: username@websitename.extension
    - username: цифры, латинские буквы, тире, подчеркивания
    - websitename: только цифры и латинские буквы
    - extension: только латинские буквы, макс. длина 3
    """
    if email.count('@') != 1:
        return False
    username, rest = email.split('@')
    if not re.match(r'^[a-zA-Z0-9_-]+$', username):
        return False
    if '.' not in rest:
        return False
    parts = rest.split('.')
    if len(parts) != 2:
        return False
    
    websitename, extension = parts
    if not re.match(r'^[a-zA-Z0-9]+$', websitename):
        return False
    if not re.match(r'^[a-zA-Z]{1,3}$', extension):
        return False
    
    return True

def filter_mail(emails):
    """
    Фильтрует список email, оставляя только корректные
    """
    return list(filter(fun, emails))

if __name__ == '__main__':
    n = int(input())
    emails = []
    for _ in range(n):
        emails.append(input())
    
    filtered_emails = filter_mail(emails)
    filtered_emails.sort()
    print(filtered_emails)