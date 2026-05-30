import subprocess
import pytest
import os
import csv

INTERPRETER = 'python'



def run_script(filename, input_data=None):
    proc = subprocess.run(
        [INTERPRETER, filename],
        input='\n'.join(input_data if input_data else []),
        capture_output=True,
        text=True,
        check=False
    )
    return proc.stdout.strip()


test_data = {

    'hello': [
        ([], 'Hello, World!')
    ],
    

    'python_if_else': [
        ('1', 'Weird'),
        ('3', 'Weird'),
        ('99', 'Weird'),
        ('2', 'Not Weird'),
        ('4', 'Not Weird'),
        ('6', 'Weird'),
        ('20', 'Weird'),
        ('22', 'Not Weird'),
        ('100', 'Not Weird')
    ],
    

    'arithmetic_operators': [
        (['3', '5'], ['8', '-2', '15']),
        (['10', '2'], ['12', '8', '20']),
        (['1', '1'], ['2', '0', '1']),
        (['100', '50'], ['150', '50', '5000'])
    ],
    

    'division': [
        (['3', '5'], ['0', '0.6']),
        (['10', '3'], ['3', '3.3333333333333335']),
        (['0', '5'], ['0', '0.0']),
        (['5', '0'], ['Деление на ноль невозможно'])
    ],
    

    'loops': [
        (['1'], ['0']),
        (['3'], ['0', '1', '4']),
        (['5'], ['0', '1', '4', '9', '16']),
        (['2'], ['0', '1'])
    ],
    

    'print_function': [
        (['1'], '1'),
        (['3'], '123'),
        (['5'], '12345'),
        (['2'], '12')
    ],
    

    'second_score': [
        (['5', '2 3 6 6 5'], '5'),
        (['4', '1 2 2 4'], '2'),
        (['3', '10 10 9'], '9'),
        (['6', '5 5 5 5 5 4'], '4')
    ],
    

    'nested_list': [
        (['5', 'Гарри', '37.21', 'Берри', '37.21', 'Тина', '37.2', 'Акрити', '41', 'Харш', '39'], 
         ['Берри', 'Гарри']),
        (['4', 'John', '50.0', 'Jane', '60.0', 'Bob', '50.0', 'Alice', '70.0'],
         ['Bob', 'John']),
        (['3', 'Anna', '80.5', 'Ben', '85.0', 'Clara', '80.5'],
         ['Anna', 'Clara']),
        (['2', 'Alex', '90.0', 'Bella', '95.0'],
         ['Alex'])
    ],
    

    'lists': [
        (['12', 'insert 0 5', 'insert 1 10', 'insert 0 6', 'print', 'remove 6', 
          'append 9', 'append 1', 'sort', 'print', 'pop', 'reverse', 'print'],
         ['[6, 5, 10]', '[1, 5, 9, 10]', '[9, 5, 1]']),
        (['5', 'append 1', 'append 2', 'append 3', 'print', 'pop', 'print'],
         ['[1, 2, 3]', '[1, 2]']),
        (['6', 'insert 0 5', 'insert 0 4', 'insert 0 3', 'print', 'remove 4', 'reverse', 'print'],
         ['[3, 4, 5]', '[5, 3]'])
    ],
    

    'swap_case': [
        (['Www.MosPolytech.ru'], 'wWW.mOSpOLYTECH.RU'),
        (['Pythonist 2'], 'pYTHONIST 2'),
        (['Hello World!'], 'hELLO wORLD!'),
        (['12345'], '12345')
    ],
    

    'split_and_join': [
        (['this is a string   '], 'this-is-a-string'),
        (['hello world'], 'hello-world'),
        (['one two three four'], 'one-two-three-four')
    ],
    

    'anagram': [
        (['listen', 'silent'], 'YES'),
        (['triangle', 'integral'], 'YES'),
        (['hello', 'world'], 'NO'),
        (['abc', 'abcd'], 'NO')
    ],
    

    'metro': [
        (['3', '10 20', '15 25', '30 40', '20'], '2'),
        (['2', '5 15', '10 12', '10'], '2'),
        (['1', '0 60', '30'], '1'),
        (['3', '1 5', '6 10', '11 15', '7'], '1')
    ],
    

    'minion_game': [
        (['BANANA'], 'Стюарт 12'),
        (['A'], 'Кевин 1'),
        (['B'], 'Стюарт 1')
    ],
    

    'is_leap': [
        (['2000'], 'True'),
        (['1900'], 'False'),
        (['2024'], 'True'),
        (['2100'], 'False'),
        (['2400'], 'True')
    ],
    

    'happiness': [
        (['3 2', '1 5 3', '3 1', '5 7'], '1'),
        (['5 2', '1 2 3 4 5', '1 3 5', '2 4'], '1'),
        (['4 2', '1 1 2 2', '1', '2'], '0')
    ],
    

    'pirate_ship': [
        (['10 3', 'Золото 5 100', 'Серебро 4 60', 'Бронза 3 30'], 
         ['Золото 5 100', 'Серебро 4 60', 'Бронза 1 10.0']),
        (['5 2', 'Алмаз 3 90', 'Изумруд 4 80'],
         ['Алмаз 3 90', 'Изумруд 2 40.0']),
        (['0 2', 'Золото 5 100', 'Серебро 4 60'], '')
    ],
    

    'matrix_mult': [
        (['2', '1 2', '3 4', '5 6', '7 8'],
         ['19 22', '43 50']),
        (['2', '1 0', '0 1', '5 6', '7 8'],
         ['5 6', '7 8']),
        (['2', '0 0', '0 0', '1 2', '3 4'],
         ['0 0', '0 0']),
        (['3', '1 0 0', '0 1 0', '0 0 1', '1 2 3', '4 5 6', '7 8 9'],
         ['1 2 3', '4 5 6', '7 8 9'])
    ]
}


@pytest.mark.parametrize("input_data, expected", test_data['hello'])
def test_hello(input_data, expected):
    assert run_script('hello.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['python_if_else'])
def test_python_if_else(input_data, expected):
    assert run_script('if_else.py', [input_data]) == expected


@pytest.mark.parametrize("input_data, expected", test_data['arithmetic_operators'])
def test_arithmetic_operators(input_data, expected):
    assert run_script('arithmetic_operators.py', input_data).split('\n') == expected


@pytest.mark.parametrize("input_data, expected", test_data['division'])
def test_division(input_data, expected):
    if isinstance(expected, list):
        assert run_script('division.py', input_data).split('\n') == expected
    else:
        assert expected in run_script('division.py', input_data)


@pytest.mark.parametrize("input_data, expected", test_data['loops'])
def test_loops(input_data, expected):
    assert run_script('loops.py', input_data).split('\n') == expected


@pytest.mark.parametrize("input_data, expected", test_data['print_function'])
def test_print_function(input_data, expected):
    assert run_script('print_function.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['second_score'])
def test_second_score(input_data, expected):
    assert run_script('second_score.py', input_data) == expected

def test_nested_list():
    input_data = ['5', 'Harry', '37.21', 'Berry', '37.21', 'Tina', '37.2', 'Akriti', '41', 'Harsh', '39']
    output = run_script('nested_list.py', input_data)
    assert 'Berry' in output
    assert 'Harry' in output


def test_lists():
    input_data = ['12', 'insert 0 5', 'insert 1 10', 'insert 0 6', 'print',
                  'remove 6', 'append 9', 'append 1', 'sort', 'print',
                  'pop', 'reverse', 'print']
    output = run_script('lists.py', input_data)
    assert '[6, 5, 10]' in output
    assert '[1, 5, 9, 10]' in output
    assert '[9, 5, 1]' in output


@pytest.mark.parametrize("input_data, expected", test_data['swap_case'])
def test_swap_case(input_data, expected):
    assert run_script('swap_case.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['split_and_join'])
def test_split_and_join(input_data, expected):
    assert run_script('split_and_join.py', input_data) == expected


def test_max_word_1():
    with open('example.txt', 'w', encoding='utf-8') as f:
        f.write("hello world programming python")
    result = run_script('max_word.py', [])
    assert result == "programming"

def test_max_word_2():
    with open('example.txt', 'w', encoding='utf-8') as f:
        f.write("cat dog elephant bird")
    result = run_script('max_word.py', [])
    assert result == "elephant"

def test_max_word_3():
    with open('example.txt', 'w', encoding='utf-8') as f:
        f.write("Hello, world! This is a test.")
    result = run_script('max_word.py', [])
    assert result in ["Hello\nworld", "world\nHello"]


def test_price_sum_1():
    with open('products.csv', 'w', encoding='utf-8', newline='') as f:
        f.write("категория,сумма\nвзрослый,100.50\nпенсионер,200.75\nребёнок,50.25\nвзрослый,300.00")
    assert run_script('price_sum.py', []) == "400.50 200.75 50.25"

def test_price_sum_2():
    with open('products.csv', 'w', encoding='utf-8', newline='') as f:
        f.write("категория,сумма\nвзрослый,0\nпенсионер,0\nребёнок,0")
    assert run_script('price_sum.py', []) == "0.00 0.00 0.00"

def test_price_sum_3():
    with open('products.csv', 'w', encoding='utf-8', newline='') as f:
        f.write("категория,сумма\nвзрослый,1000.99\nвзрослый,2000.01")
    assert run_script('price_sum.py', []) == "3001.00 0.00 0.00"


@pytest.mark.parametrize("input_data, expected", test_data['anagram'])
def test_anagram(input_data, expected):
    assert run_script('anagram.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['metro'])
def test_metro(input_data, expected):
    assert run_script('metro.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['minion_game'])
def test_minion_game(input_data, expected):
    assert run_script('minion_game.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['is_leap'])
def test_is_leap(input_data, expected):
    assert run_script('is_leap.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['happiness'])
def test_happiness(input_data, expected):
    assert run_script('happiness.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['pirate_ship'])
def test_pirate_ship(input_data, expected):
    result = run_script('pirate_ship.py', input_data)
    if expected == '':
        assert result == ''
    else:
        assert result.split('\n') == expected


@pytest.mark.parametrize("input_data, expected", test_data['matrix_mult'])
def test_matrix_mult(input_data, expected):
    assert run_script('matrix_mult.py', input_data).split('\n') == expected
