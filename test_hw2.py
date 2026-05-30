"""
Тесты для всех задач домашнего задания
Всего 80+ тестов, покрывающих все задачи
"""

import pytest
import os
import tempfile
import random
import math
import sys
from unittest.mock import patch
from io import StringIO
import json
import re
from log_decorator import *


try:
    from fact import fact_rec, fact_it, fact_rec_memo
except ImportError:
    fact_rec = fact_it = fact_rec_memo = None

try:
    from show_employee import show_employee
except ImportError:
    show_employee = None

try:
    from sum_and_sub import sum_and_sub
except ImportError:
    sum_and_sub = None

try:
    from process_list import process_list, process_list_lc, process_list_gen
except ImportError:
    process_list = process_list_lc = process_list_gen = None

try:
    from my_sum import my_sum
except ImportError:
    my_sum = None

try:
    import my_sum_argv
except ImportError:
    my_sum_argv = None

try:
    from files_sort import get_files_by_extension
except ImportError:
    get_files_by_extension = None

try:
    from file_search import find_file_recursive, read_first_lines
except ImportError:
    find_file_recursive = read_first_lines = None

try:
    from email_validation import fun, filter_mail
except ImportError:
    fun = filter_mail = None

try:
    from fibonacci import fibonacci
except ImportError:
    fibonacci = None

try:
    from average_scores import compute_average_scores
except ImportError:
    compute_average_scores = None

try:
    from plane_angle import Point, plane_angle
except ImportError:
    Point = plane_angle = None

try:
    from phone_number import format_phone_number, sort_phone_numbers
except ImportError:
    format_phone_number = sort_phone_numbers = None

try:
    from people_sort import format_name, sort_people_by_age
except ImportError:
    format_name = sort_people_by_age = None

try:
    from complex_numbers import Complex
except ImportError:
    Complex = None

try:
    from circle_square_mk import circle_square_mk, estimate_error
except ImportError:
    circle_square_mk = estimate_error = None

try:
    from log_decorator import function_logger, function_logger_json
except ImportError:
    function_logger = function_logger_json = None



@pytest.mark.skipif(fact_rec is None, reason="Файл fact.py не найден")
class TestFactorial:
    """Тесты для функций вычисления факториала"""
    
    def test_fact_rec_basic(self):
        """Тест рекурсивной функции с базовыми значениями"""
        assert fact_rec(1) == 1
        assert fact_rec(2) == 2
        assert fact_rec(3) == 6
        assert fact_rec(4) == 24
        assert fact_rec(5) == 120
        assert fact_rec(10) == 3628800
    
    def test_fact_it_basic(self):
        """Тест итерационной функции с базовыми значениями"""
        assert fact_it(1) == 1
        assert fact_it(2) == 2
        assert fact_it(3) == 6
        assert fact_it(4) == 24
        assert fact_it(5) == 120
        assert fact_it(10) == 3628800
    
    def test_fact_rec_memo(self):
        """Тест рекурсивной функции с мемоизацией"""
        assert fact_rec_memo(1) == 1
        assert fact_rec_memo(2) == 2
        assert fact_rec_memo(3) == 6
        assert fact_rec_memo(4) == 24
        assert fact_rec_memo(5) == 120
    
    def test_fact_consistency(self):
        """Проверка, что все функции дают одинаковый результат"""
        for n in [1, 3, 5, 7, 10]:
            assert fact_rec(n) == fact_it(n) == fact_rec_memo(n)
    
    def test_fact_large_value(self):
        """Тест с большим значением (в пределах ограничений)"""
        assert fact_it(20) == 2432902008176640000
    
    def test_fact_invalid_input(self):
        """Тест с некорректными входными данными"""
        with pytest.raises((ValueError, TypeError)):
            fact_rec(0)
        with pytest.raises((ValueError, TypeError)):
            fact_it(100001)
        with pytest.raises((ValueError, TypeError)):
            fact_rec(3.5)
        with pytest.raises((ValueError, TypeError)):
            fact_it("10")



@pytest.mark.skipif(show_employee is None, reason="Файл show_employee.py не найден")
class TestShowEmployee:
    """Тесты для функции show_employee"""
    
    def test_with_salary_integer(self):
        """Тест с целочисленной зарплатой"""
        assert show_employee("Иванов Иван", 50000) == "Иванов Иван: 50000 ₽"
    
    def test_with_salary_float(self):
        """Тест с дробной зарплатой"""
        assert show_employee("Петров Петр", 75000.5) == "Петров Петр: 75000.5 ₽"
    
    def test_without_salary(self):
        """Тест без указания зарплаты (должна быть 100000)"""
        assert show_employee("Сидоров Сидор") == "Сидоров Сидор: 100000 ₽"
    
    def test_zero_salary(self):
        """Тест с нулевой зарплатой"""
        assert show_employee("Zero Salary", 0) == "Zero Salary: 0 ₽"
    
    def test_large_salary(self):
        """Тест с большой зарплатой"""
        assert show_employee("Rich Person", 9999999) == "Rich Person: 9999999 ₽"
    
    def test_empty_name(self):
        """Тест с пустым именем"""
        assert show_employee("", 50000) == ": 50000 ₽"
    
    def test_invalid_input(self):
        """Тест с некорректными типами данных"""
        with pytest.raises(TypeError):
            show_employee(123, 50000)
        with pytest.raises(TypeError):
            show_employee("Name", "50000")
        with pytest.raises(ValueError):
            show_employee("Name", -1000)



@pytest.mark.skipif(sum_and_sub is None, reason="Файл sum_and_sub.py не найден")
class TestSumAndSub:
    """Тесты для функции sum_and_sub"""
    
    def test_positive_numbers(self):
        """Тест с положительными числами"""
        assert sum_and_sub(5, 3) == (8, 2)
        assert sum_and_sub(10.5, 4.2) == (14.7, 6.3)
    
    def test_negative_numbers(self):
        """Тест с отрицательными числами"""
        assert sum_and_sub(-5, -3) == (-8, -2)
        assert sum_and_sub(-10, 7) == (-3, -17)
    
    def test_zero(self):
        """Тест с нулем"""
        assert sum_and_sub(0, 5) == (5, -5)
        assert sum_and_sub(0, 0) == (0, 0)
    
    def test_mixed_types(self):
        """Тест со смешанными типами (int и float)"""
        result = sum_and_sub(5, 3.2)
        assert abs(result[0] - 8.2) < 1e-10
        assert abs(result[1] - 1.8) < 1e-10
    
    def test_large_numbers(self):
        """Тест с большими числами"""
        result = sum_and_sub(1e6, 1e6)
        assert result[0] == 2e6
        assert result[1] == 0
    
    def test_small_numbers(self):
        """Тест с очень маленькими числами"""
        result = sum_and_sub(1e-10, 1e-10)
        assert abs(result[0] - 2e-10) < 1e-20
        assert result[1] == 0
    
    def test_invalid_input(self):
        """Тест с некорректными типами данных"""
        with pytest.raises(TypeError):
            sum_and_sub("5", 3)



@pytest.mark.skipif(process_list is None, reason="Файл process_list.py не найден")
class TestProcessList:
    """Тесты для функций обработки списка"""
    
    def test_process_list_basic(self):
        """Базовый тест всех трех функций"""
        input_data = [1, 2, 3, 4]
        expected = [3, 4, 9, 8]
        assert process_list(input_data) == expected
        assert process_list_lc(input_data) == expected
        assert list(process_list_gen(input_data)) == expected
    
    def test_all_even(self):
        """Тест со всеми четными числами"""
        input_data = [2, 4, 6, 8, 10]
        expected = [4, 8, 12, 16, 20]
        assert process_list(input_data) == expected
        assert process_list_lc(input_data) == expected
    
    def test_all_odd(self):
        """Тест со всеми нечетными числами"""
        input_data = [1, 3, 5, 7, 9]
        expected = [3, 9, 15, 21, 27]
        assert process_list(input_data) == expected
    
    def test_empty_list(self):
        """Тест с пустым списком"""
        assert process_list([]) == []
        assert process_list_lc([]) == []
        assert list(process_list_gen([])) == []
    
    def test_negative_numbers(self):
        """Тест с отрицательными числами"""
        input_data = [-2, -3, -4, -5]
        expected = [-4, -9, -8, -15]
        assert process_list(input_data) == expected
    
    def test_single_element(self):
        """Тест с одним элементом"""
        assert process_list([5]) == [15]
        assert process_list([6]) == [12]
    
    def test_zero(self):
        """Тест с нулем"""
        assert process_list([0]) == [0]
        assert process_list_lc([0]) == [0]
    
    def test_mixed_numbers(self):
        """Тест со смешанными числами"""
        input_data = [1, -2, 3, -4, 5, 0]
        expected = [3, -4, 9, -8, 15, 0]
        assert process_list(input_data) == expected
    
    def test_consistency(self):
        """Проверка согласованности всех трех функций"""
        test_cases = [
            [],
            [1],
            [2],
            [1, 2, 3],
            list(range(10)),
            [-5, -4, -3, -2, -1, 0],
            [100, 101, 102]
        ]
        for case in test_cases:
            assert process_list(case) == process_list_lc(case)
            assert process_list(case) == list(process_list_gen(case))


@pytest.mark.skipif(my_sum is None, reason="Файл my_sum.py не найден")
class TestMySum:
    """Тесты для функции my_sum"""
    
    def test_no_args(self):
        """Тест без аргументов"""
        assert my_sum() == 0
    
    def test_one_arg(self):
        """Тест с одним аргументом"""
        assert my_sum(5) == 5
        assert my_sum(3.14) == 3.14
        assert my_sum(-10) == -10
    
    def test_two_args(self):
        """Тест с двумя аргументами"""
        assert my_sum(1, 2) == 3
        assert my_sum(1.5, 2.5) == 4.0
    
    def test_multiple_args(self):
        """Тест с множеством аргументов"""
        assert my_sum(1, 2, 3, 4, 5) == 15
        assert my_sum(1.1, 2.2, 3.3, 4.4, 5.5) == 16.5
        assert my_sum(-1, -2, -3, -4, -5) == -15
    
    def test_mixed_types(self):
        """Тест со смешанными типами"""
        assert my_sum(1, 2.5, 3, 4.5) == 11.0
    
    def test_many_args(self):
        """Тест с большим количеством аргументов"""
        args = list(range(100))
        assert my_sum(*args) == sum(args)
    
    def test_large_numbers(self):
        """Тест с большими числами"""
        assert my_sum(1e6, 2e6, 3e6) == 6e6
    
    def test_invalid_input(self):
        """Тест с некорректными типами данных"""
        with pytest.raises(TypeError):
            my_sum(1, "2", 3)



@pytest.mark.skipif(my_sum_argv is None, reason="Файл my_sum_argv.py не найден")
class TestMySumArgv:
    """Тесты для программы с аргументами командной строки"""
    
    def test_my_sum_function(self):
        """Тест внутренней функции my_sum"""
        assert my_sum_argv.my_sum(1, 2, 3, 4, 5) == 15
        assert my_sum_argv.my_sum(1.5, 2.5, 3.0) == 7.0
    
    def test_main_with_integers(self):
        """Тест основной функции с целыми числами"""
        test_args = ['my_sum_argv.py', '1', '2', '3', '4', '5']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                my_sum_argv.main()
                assert mock_stdout.getvalue().strip() == '15'
    
    def test_main_with_floats(self):
        """Тест основной функции с дробными числами"""
        test_args = ['my_sum_argv.py', '1.5', '2.5', '3.0']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                my_sum_argv.main()
                assert mock_stdout.getvalue().strip() == '7.0'
    
    def test_main_with_mixed_numbers(self):
        """Тест со смешанными числами"""
        test_args = ['my_sum_argv.py', '1', '2.5', '3', '4.5']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                my_sum_argv.main()
                assert mock_stdout.getvalue().strip() == '11.0'
    
    def test_main_single_argument(self):
        """Тест с одним аргументом"""
        test_args = ['my_sum_argv.py', '42']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                my_sum_argv.main()
                assert mock_stdout.getvalue().strip() == '42'
    
    def test_main_no_arguments(self):
        """Тест без аргументов"""
        test_args = ['my_sum_argv.py']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                my_sum_argv.main()
                assert mock_stdout.getvalue().strip() == '0'
    
    def test_main_invalid_argument(self):
        """Тест с некорректным аргументом"""
        test_args = ['my_sum_argv.py', '1', '2', 'abc', '4']
        with patch.object(sys, 'argv', test_args):
            with pytest.raises(SystemExit):
                my_sum_argv.main()



@pytest.mark.skipif(get_files_by_extension is None, reason="Файл files_sort.py не найден")
class TestFilesSort:
    """Тесты для сортировки файлов"""
    
    @pytest.fixture
    def temp_dir_with_files(self):
        """Создает временную директорию с тестовыми файлами"""
        with tempfile.TemporaryDirectory() as tmpdir:
            files = [
                ('a.py', 'content1'),
                ('b.py', 'content2'),
                ('c.py', 'content3'),
                ('a.txt', 'content4'),
                ('b.txt', 'content5'),
                ('c.txt', 'content6'),
                ('image.jpg', 'content7'),
                ('data.csv', 'content8'),
                ('no_extension', 'content9'),
            ]
            
            for fname, content in files:
                path = os.path.join(tmpdir, fname)
                with open(path, 'w') as f:
                    f.write(content)
            
            os.mkdir(os.path.join(tmpdir, 'subdir'))
            yield tmpdir
    
    @pytest.fixture
    def temp_empty_dir(self):
        """Создает пустую временную директорию"""
        with tempfile.TemporaryDirectory() as tmpdir:
            yield tmpdir
    
    def test_get_files_by_extension(self, temp_dir_with_files):
        """Тест получения файлов по расширениям"""
        files_by_ext = get_files_by_extension(temp_dir_with_files)
        
        assert '.py' in files_by_ext
        assert '.txt' in files_by_ext
        assert '.jpg' in files_by_ext
        assert '.csv' in files_by_ext
        assert 'no_extension' in files_by_ext
        
        assert len(files_by_ext['.py']) == 3
        assert sorted(files_by_ext['.py']) == ['a.py', 'b.py', 'c.py']
    
    def test_empty_directory(self, temp_empty_dir):
        """Тест с пустой директорией"""
        files_by_ext = get_files_by_extension(temp_empty_dir)
        assert files_by_ext == {}
    
    def test_non_existent_directory(self):
        """Тест с несуществующей директорией"""
        with pytest.raises(SystemExit):
            get_files_by_extension('/non/existent/path/123456789')


@pytest.mark.skipif(find_file_recursive is None, reason="Файл file_search.py не найден")
class TestFileSearch:
    """Тесты для рекурсивного поиска файлов"""
    
    @pytest.fixture
    def temp_dir_structure(self):
        """Создает временную структуру директорий"""
        with tempfile.TemporaryDirectory() as tmpdir:
            original_dir = os.getcwd()
            os.chdir(tmpdir)
            
            os.makedirs('dir1/subdir1/subsubdir')
            os.makedirs('dir2')
            os.makedirs('dir3/empty')
            
            with open('root_file.txt', 'w') as f:
                f.write('line1\nline2\nline3\nline4\nline5\nline6\n')
            
            with open('dir1/subdir1/target.txt', 'w') as f:
                f.write('subdir file\nsecond line\nthird line')
            
            with open('dir1/subdir1/subsubdir/deep_file.txt', 'w') as f:
                f.write('deep file content')
            
            with open('dir2/other.txt', 'w') as f:
                f.write('other file content')
            
            with open('dir3/empty/target.txt', 'w') as f:
                f.write('')
            
            yield tmpdir
            os.chdir(original_dir)
    
    def test_find_file_in_root(self, temp_dir_structure):
        """Поиск файла в корневой директории"""
        found = find_file_recursive('root_file.txt', temp_dir_structure)
        assert found is not None
        assert os.path.basename(found) == 'root_file.txt'
    
    def test_find_file_in_subdir(self, temp_dir_structure):
        """Поиск файла в поддиректории"""
        found = find_file_recursive('target.txt', temp_dir_structure)
        assert found is not None
        assert os.path.basename(found) == 'target.txt'
        assert 'subdir1' in found
    
    def test_find_file_not_exist(self, temp_dir_structure):
        """Поиск несуществующего файла"""
        found = find_file_recursive('nonexistent.xyz', temp_dir_structure)
        assert found is None
    
    def test_read_first_lines_normal(self, temp_dir_structure):
        """Чтение первых строк из файла"""
        found = find_file_recursive('root_file.txt', temp_dir_structure)
        lines = read_first_lines(found, 3)
        assert len(lines) == 3
        assert lines[0] == 'line1'
        assert lines[1] == 'line2'
        assert lines[2] == 'line3'
    
    def test_read_first_lines_empty_file(self, temp_dir_structure):
        """Чтение из пустого файла"""
        found = find_file_recursive('target.txt', os.path.join(temp_dir_structure, 'dir3/empty'))
        if found:
            lines = read_first_lines(found, 5)
            assert len(lines) == 0
    
    def test_find_deep_file(self, temp_dir_structure):
        """Поиск файла на большой глубине"""
        found = find_file_recursive('deep_file.txt', temp_dir_structure)
        assert found is not None
        assert 'subsubdir' in found



@pytest.mark.skipif(fun is None, reason="Файл email_validation.py не найден")
class TestEmailValidation:
    """Тесты для валидации email"""
    
    def test_valid_emails(self):
        """Корректные email адреса"""
        valid_emails = [
            'user@example.com',
            'user-name@example.com',
            'user_name@example.com',
            'user123@example.com',
            'user@example.ru',
            'user@example.c',
            'user@example.org',
            'a@b.cc',
        ]
        for email in valid_emails:
            assert fun(email) is True, f"Email {email} должен быть валидным"
    
    def test_invalid_emails(self):
        """Некорректные email адреса"""
        invalid_emails = [
            'user@example.comm',
            'user@example.123',
            'user@ex@ample.com',
            'user@example.',
            'user@exa mple.com',
            'user@exa*mple.com',
            'us#er@example.com',
            'user@example',
            '@example.com',
            'user@.com',
            'user@example.c0m',
            'user@-example.com',
            'user@example-.com',
            'user@exa_mple.com',
            'test-123_456@domain.name',
        ]
        for email in invalid_emails:
            assert fun(email) is False, f"Email {email} должен быть невалидным"
    
    def test_edge_cases(self):
        """Граничные случаи"""
        assert fun('a@b.c') is True
        assert fun('a@b.cc') is True
        assert fun('a@b.ccc') is True
        assert fun('a@b.cccc') is False
    



@pytest.mark.skipif(fibonacci is None, reason="Файл fibonacci.py не найден")
class TestFibonacci:
    """Тесты для чисел Фибоначчи"""
    
    def test_fibonacci_basic(self):
        """Базовые тесты"""
        assert fibonacci(1) == [0]
        assert fibonacci(2) == [0, 1]
        assert fibonacci(3) == [0, 1, 1]
        assert fibonacci(4) == [0, 1, 1, 2]
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(6) == [0, 1, 1, 2, 3, 5]
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    
    def test_fibonacci_zero(self):
        """n = 0"""
        assert fibonacci(0) == []
    
    def test_fibonacci_negative(self):
        """Отрицательное n"""
        assert fibonacci(-5) == []
    
    def test_fibonacci_max_limit(self):
        """Максимальное значение по условию"""
        result = fibonacci(15)
        assert len(result) == 15
        assert result[14] == 377


@pytest.mark.skipif(compute_average_scores is None, reason="Файл average_scores.py не найден")
class TestAverageScores:
    """Тесты для средних оценок"""
    
    def test_basic_case(self):
        """Пример из условия"""
        scores = [
            (89, 90, 78, 93, 80),
            (90, 91, 85, 88, 86),
            (91, 92, 83, 89, 90.5)
        ]
        result = compute_average_scores(scores)
        expected = (90.0, 91.0, 82.0, 90.0, 85.5)
        assert result == expected
    
    def test_one_student(self):
        """Один студент"""
        scores = [(85,), (90,), (95,)]
        result = compute_average_scores(scores)
        assert result == (90.0,)
    
    def test_one_subject(self):
        """Один предмет"""
        scores = [(85, 90, 95, 100)]
        result = compute_average_scores(scores)
        assert result == (85.0, 90.0, 95.0, 100.0)
    
    def test_all_same_scores(self):
        """Все оценки одинаковые"""
        scores = [(75, 75, 75), (75, 75, 75), (75, 75, 75)]
        result = compute_average_scores(scores)
        assert result == (75.0, 75.0, 75.0)
    
    def test_zero_scores(self):
        """Нулевые оценки"""
        scores = [(0, 0, 0), (0, 0, 0)]
        result = compute_average_scores(scores)
        assert result == (0.0, 0.0, 0.0)
    
    def test_max_scores(self):
        """Максимальные оценки"""
        scores = [(100, 100), (100, 100)]
        result = compute_average_scores(scores)
        assert result == (100.0, 100.0)
    
    def test_empty_input(self):
        """Пустой входной список"""
        assert compute_average_scores([]) == ()
    
    def test_precision(self):
        """Проверка точности до 1 десятичного знака"""
        scores = [(89.5, 90.2), (90.1, 91.3)]
        result = compute_average_scores(scores)
        assert result[0] == 89.8
        assert result[1] == 90.8
    
    def test_invalid_input(self):
        """Некорректные входные данные"""
        with pytest.raises((ValueError, TypeError)):
            compute_average_scores([(85, 90), (80,)])
        
        with pytest.raises((ValueError, TypeError)):
            compute_average_scores([(101, 90)])



@pytest.mark.skipif(Point is None or plane_angle is None, reason="Файл plane_angle.py не найден")
class TestPlaneAngle:
    """Тесты для угла между плоскостями"""
    
    def test_point_creation(self):
        """Создание точки"""
        p = Point(1, 2, 3)
        assert p.x == 1
        assert p.y == 2
        assert p.z == 3
    
    def test_point_subtraction(self):
        """Вычитание точек"""
        p1 = Point(1, 2, 3)
        p2 = Point(4, 5, 6)
        p3 = p2 - p1
        assert p3.x == 3
        assert p3.y == 3
        assert p3.z == 3
    
    def test_dot_product(self):
        """Скалярное произведение"""
        p1 = Point(1, 2, 3)
        p2 = Point(4, 5, 6)
        assert p1.dot(p2) == 32
    
    def test_cross_product(self):
        """Векторное произведение"""
        p1 = Point(1, 0, 0)
        p2 = Point(0, 1, 0)
        p3 = p1.cross(p2)
        assert p3.x == 0
        assert p3.y == 0
        assert p3.z == 1
    
    def test_norm(self):
        """Длина вектора"""
        p = Point(3, 4, 0)
        assert p.norm() == 5
    
    def test_plane_angle_cube(self):
        """Угол между смежными гранями куба = 90°"""
        A = Point(0, 0, 0)
        B = Point(1, 0, 0)
        C = Point(1, 1, 0)
        D = Point(1, 1, 1)
        angle = plane_angle(A, B, C, D)
        assert abs(angle - 90) < 1e-10
    
    def test_plane_angle_parallel(self):
        """Параллельные плоскости"""
        A = Point(0, 0, 0)
        B = Point(1, 0, 0)
        C = Point(0, 1, 0)
        D = Point(1, 1, 0)
        angle = plane_angle(A, B, C, D)
        assert abs(angle - 0) < 1e-10 or abs(angle - 180) < 1e-10
    
    
    def test_invalid_input_collinear(self):
        """Вырожденная плоскость"""
        A = Point(0, 0, 0)
        B = Point(1, 0, 0)
        C = Point(2, 0, 0)
        D = Point(0, 1, 0)
        with pytest.raises(ValueError):
            plane_angle(A, B, C, D)


@pytest.mark.skipif(format_phone_number is None, reason="Файл phone_number.py не найден")
class TestPhoneNumber:
    """Тесты для форматирования номеров телефона"""
    
    def test_format_11_digits_8_prefix(self):
        """11 цифр, начинается с 8"""
        assert format_phone_number('89876543210') == '+7 (987) 654-32-10'
    
    def test_format_11_digits_7_prefix(self):
        """11 цифр, начинается с 7"""
        assert format_phone_number('79876543210') == '+7 (987) 654-32-10'
    
    def test_format_11_digits_plus7_prefix(self):
        """+7 в начале"""
        assert format_phone_number('+79876543210') == '+7 (987) 654-32-10'
    
    def test_format_10_digits(self):
        """10 цифр без префикса"""
        assert format_phone_number('9876543210') == '+7 (987) 654-32-10'
    
    def test_format_with_dashes(self):
        """С дефисами"""
        assert format_phone_number('8-987-654-32-10') == '+7 (987) 654-32-10'
    
    def test_sort_phone_numbers(self):
        """Сортировка номеров"""
        phones = ['89876543210', '79123456789', '9123456789']
        sorted_phones = sort_phone_numbers(phones)
        extracted = [int(re.sub(r'\D', '', p)) for p in sorted_phones]
        assert extracted == sorted(extracted)
    
    def test_invalid_length(self):
        """Слишком короткий номер"""
        with pytest.raises(ValueError):
            format_phone_number('12345')


@pytest.mark.skipif(format_name is None, reason="Файл people_sort.py не найден")
class TestPeopleSort:
    """Тесты для сортировки людей"""
    
    def test_format_name_male(self):
        """Форматирование имени для мужчины"""
        assert format_name('Mike', 'Thomson', 'M') == 'Mr. Mike Thomson'
    
    def test_format_name_female(self):
        """Форматирование имени для женщины"""
        assert format_name('Andria', 'Bustle', 'F') == 'Ms. Andria Bustle'
    
    def test_format_name_other(self):
        """Форматирование имени для другого пола"""
        assert format_name('Alex', 'Smith', 'X') == 'Alex Smith'
    
    def test_sort_people_by_age(self):
        """Сортировка людей по возрасту"""
        people = [
            ['Robert', 'Bustle', '32', 'M'],
            ['Mike', 'Thomson', '20', 'M'],
            ['Andria', 'Bustle', '30', 'F']
        ]
        sorted_people = sort_people_by_age(people)
        assert sorted_people[0][2] == 20
        assert sorted_people[1][2] == 30
        assert sorted_people[2][2] == 32
    
    def test_sort_stable(self):
        """Проверка стабильности сортировки"""
        people = [
            ['John', 'Doe', '25', 'M'],
            ['Jane', 'Doe', '25', 'F'],
            ['Bob', 'Smith', '25', 'M']
        ]
        sorted_people = sort_people_by_age(people)
        assert sorted_people[0][0] == 'John'
        assert sorted_people[1][0] == 'Jane'
        assert sorted_people[2][0] == 'Bob'


@pytest.mark.skipif(Complex is None, reason="Файл complex_numbers.py не найден")
class TestComplexNumbers:
    """Тесты для операций с комплексными числами"""
    
    def test_creation(self):
        """Создание комплексного числа"""
        c = Complex(2, 3)
        assert c.real == 2
        assert c.imag == 3
    
    def test_addition(self):
        """Сложение"""
        c1 = Complex(2, 1)
        c2 = Complex(5, 6)
        result = c1 + c2
        assert result.real == 7
        assert result.imag == 7
    
    def test_subtraction(self):
        """Вычитание"""
        c1 = Complex(2, 1)
        c2 = Complex(5, 6)
        result = c1 - c2
        assert result.real == -3
        assert result.imag == -5
    
    def test_multiplication(self):
        """Умножение"""
        c1 = Complex(2, 1)
        c2 = Complex(5, 6)
        result = c1 * c2
        assert result.real == 4
        assert result.imag == 17
    
    def test_division(self):
        """Деление"""
        c1 = Complex(2, 1)
        c2 = Complex(5, 6)
        result = c1 / c2
        assert abs(result.real - 0.26) < 0.01
        assert abs(result.imag + 0.11) < 0.01
    
    def test_modulus(self):
        """Модуль числа"""
        c = Complex(3, 4)
        assert abs(c.mod() - 5) < 1e-10
    
    def test_string_representation(self):
        """Строковое представление"""
        c = Complex(2, 1)
        assert str(c) == "2.00+1.00i"
        c = Complex(2, -1)
        assert str(c) == "2.00-1.00i"
    
    def test_division_by_zero(self):
        """Деление на ноль"""
        c1 = Complex(1, 0)
        c2 = Complex(0, 0)
        with pytest.raises(ZeroDivisionError):
            c1 / c2


@pytest.mark.skipif(circle_square_mk is None, reason="Файл circle_square_mk.py не найден")
class TestMonteCarlo:
    """Тесты для метода Монте-Карло"""
    
    def test_circle_square_mk_basic(self):
        """Базовый тест с фиксированным seed"""
        random.seed(42)
        area = circle_square_mk(1, 10000)
        assert abs(area - math.pi) < 0.2
    
    def test_circle_square_mk_zero_radius(self):
        """Нулевой радиус"""
        with pytest.raises(ValueError):
            circle_square_mk(0, 100)
    
    def test_circle_square_mk_zero_n(self):
        """Нулевое количество экспериментов"""
        with pytest.raises(ValueError):
            circle_square_mk(5, 0)
    
    def test_circle_square_mk_negative_radius(self):
        """Отрицательный радиус"""
        with pytest.raises(ValueError):
            circle_square_mk(-5, 100)


@pytest.mark.skipif(function_logger is None, reason="Файл log_decorator.py не найден")
class TestLogDecorator:
    """Тесты для декоратора логирования"""
    
    def test_function_logger_creates_file(self):
        """Создание файла лога"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'test.log')
            
            @function_logger(log_file)
            def test_func(x):
                return x * 2
            
            test_func(5)
            assert os.path.exists(log_file)
    
    def test_function_logger_no_return(self):
        """Функция без возвращаемого значения"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'test.log')
            
            @function_logger(log_file)
            def test_func():
                pass
            
            test_func()
            with open(log_file, 'r') as f:
                content = f.read()
                assert 'test_func' in content
    
    def test_function_logger_exception(self):
        """Функция, вызывающая исключение"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'test.log')
            
            @function_logger(log_file)
            def test_func():
                raise ValueError("Test error")
            
            with pytest.raises(ValueError):
                test_func()
            
            with open(log_file, 'r') as f:
                content = f.read()
                assert 'Error' in content or 'ValueError' in content
    
    def test_function_logger_json(self):
        """Логирование в JSON формате"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'test.json')
            
            @function_logger_json(log_file)
            def test_func(x):
                return x * 2
            
            test_func(10)
            with open(log_file, 'r') as f:
                line = f.readline()
                log_entry = json.loads(line)
                assert log_entry['function'] == 'test_func'

@pytest.mark.skipif(function_logger is None, reason="Файл log_decorator.py не найден")
class TestLogDecoratorCritical:
    """Критические тесты для декоратора логирования"""
    
    def test_function_logger_basic_functionality(self):
        """Тест 1: Проверка базовой функциональности - логирование аргументов и результата"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'logs.log')
            
            @function_logger(log_file)
            def add(a, b):
                return a + b
            
            result = add(5, 3)
            assert result == 8
            
            with open(log_file, 'r', encoding='utf-8') as f:
                log_content = f.read()
            
            assert 'add' in log_content
            assert 'Args: (5, 3)' in log_content
            assert 'Return: 8' in log_content
            assert 'Execution time:' in log_content
    
    def test_function_logger_error_handling(self):
        """Тест 2: Проверка обработки ошибок - логирование исключений"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'test.log')
            
            @function_logger(log_file)
            def divide(a, b):
                return a / b

            with pytest.raises(ZeroDivisionError):
                divide(10, 0)

            with open(log_file, 'r', encoding='utf-8') as f:
                log_content = f.read()
            
            assert 'divide' in log_content
            assert 'Args: (10, 0)' in log_content
            assert 'Error: division by zero' in log_content or 'Error: ZeroDivisionError' in log_content
            assert 'Return: -' in log_content
    
    def test_function_logger_json_format(self):
        """Тест 3: Проверка JSON формата - структура и типы данных"""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, 'test.json')
            
            @function_logger_json(log_file)
            def multiply(x, y):
                return x * y
            
            result = multiply(4, 5)
            assert result == 20

            with open(log_file, 'r', encoding='utf-8') as f:
                log_entry = json.loads(f.readline())

            assert 'function' in log_entry
            assert 'start_time' in log_entry
            assert 'end_time' in log_entry
            assert 'args' in log_entry
            assert 'kwargs' in log_entry
            assert 'return' in log_entry
            assert 'error' in log_entry
            assert 'execution_time' in log_entry
            assert log_entry['function'] == 'multiply'
            assert log_entry['args'] == '(4, 5)'
            assert log_entry['return'] == '20'
            assert log_entry['error'] is None
            assert isinstance(log_entry['execution_time'], float)
            assert log_entry['execution_time'] > 0

if __name__ == '__main__':
    pytest.main(['-v', __file__])