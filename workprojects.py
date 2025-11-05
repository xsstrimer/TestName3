def first():
    # просим пользователя ввести строку
    text = input("введите строку: ")

    # приводим строку к нижнему регистру, чтобы не было разницы между заглавными и строчными буквами
    text_lower = text.lower()

    # удаляем пробелы, чтобы учитывать только буквы и цифры
    text_clean = text_lower.replace(" ", "")

    # проверяем, равна ли строка своему обратному варианту
    if text_clean == text_clean[::-1]:
        # если равна, значит это палиндром
        print("строка является палиндромом")
    else:
        # если не равна, значит это не палиндром
        print("строка не является палиндромом")

def second():
    # перебираем числа от 1 до 1000 включительно
    for number in range(1, 1001):
        # проверяем, делится ли число на 7
        if number % 7 == 0:
            # проверяем, не делится ли число на 5
            if number % 5 != 0:
                # выводим число, если оно подходит под условие
                print(number)

def third():
    # просим пользователя ввести число
    number = input("введите число: ")

    # считаем, сколько раз символ '3' встречается в строке
    count_threes = number.count("3")

    # выводим результат
    print("количество цифр 3 в числе:", count_threes)

def fourth():
    # просим пользователя ввести число
    number = int(input("введите число: "))

    # перебираем числа от 1 до самого числа включительно
    for i in range(1, number + 1):
        # проверяем, является ли i делителем
        if number % i == 0:
            # выводим делитель
            print(i)

def five():
    # ищем простые числа от 2 до 100
    primes = []
    for num in range(2, 101):
        is_prime = True
        # проверяем делимость числа на все от 2 до корня
        for div in range(2, int(num ** 0.5) + 1):
            if num % div == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    print("простые числа от 2 до 100:", primes)


def six(number):
    # берем каждую цифру числа и суммируем
    total = sum(int(digit) for digit in str(abs(number)))
    print(f"сумма цифр числа {number} = {total}")

#six(1234)   # выведет сумму 1+2+3+4 = 10
#six(505)    # выведет 10

def seven():
    # таблица умножения от 1 до 10
    for i in range(1, 11):
        row = []
        for j in range(1, 11):
            row.append(i * j)
        print(row)


def eight(text):
    # считаем, сколько раз встречается "aba"
    count = 0
    for i in range(len(text) - 2):  # -2 чтобы не выйти за границы
        if text[i:i+3] == "aba":
            count += 1
    print(f'"aba" встречается {count} раз')


#eight("abacaba")       # 2 раза
#eight("zzabaaba")      # 2 раза
#eight("hello")         # 0 раз

def nine(n: int) -> int:
    if n == 1:
        return 1
    return n + nine(n - 1)


def ten(n: int):
    result = []
    power = 1
    while power <= n:
        result.append(power)
        power *= 2
    return result


def eleven(numbers: list) -> list:
    return [x * 2 if x < 0 else x for x in numbers]


def twelve(numbers: list) -> bool:
    for i in range(1, len(numbers)):
        if numbers[i] <= numbers[i - 1]:  # если найдено нарушение строгого возрастания
            return False
    return True


def thirteen(num: int) -> int:
    product = 1
    for digit in str(num):
        product *= int(digit)  # умножаем цифры по очереди
    return product


def fourteen(numbers: list) -> list:
    return [numbers[i] for i in range(0, len(numbers), 2)]


def fifteen(numbers: list) -> int:
    return len(set(numbers))  # множество хранит только уникальные значения


def sixteen(numbers: list) -> int:
    return sum(x for x in numbers if x % 3 == 0 and x % 5 != 0)

#17
def seventeen(numbers: list) -> int:
    evens = [x for x in numbers if x % 2 == 0]
    return max(evens) if evens else 0


#18
def eighteen(numbers: list) -> int:
    count = 0
    for i in range(1, len(numbers)):
        if numbers[i] == numbers[i - 1]:
            count += 1
    return count


#19
def nineteen(num: int) -> int:
    return min(int(d) for d in str(num))


#20
def twenty(n: int = 10) -> int:
    # ways[i] = количество способов дойти до числа i
    ways = [0] * (n + 1)
    ways[1] = 1
    for i in range(2, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]  # шаг на 1 или на 2
    return ways[n]


#21
def twentyone(numbers: list) -> int:
    return sum(1 for x in numbers if x % 5 == 3)


#22
def twentytwo(numbers: list) -> int:
    avg = sum(numbers) / len(numbers)
    return sum(x for x in numbers if x > avg)


#23
def twentythree(numbers: list) -> tuple:
    even_sum = sum(numbers[i] for i in range(0, len(numbers), 2))
    odd_sum = sum(numbers[i] for i in range(1, len(numbers), 2))
    return even_sum, odd_sum

# 24
def twentyfour(numbers: list) -> int:
    return numbers.index(max(numbers))


# 25
def twentyfive(numbers: list) -> int:
    if not numbers:
        return 0
    max_len = cur_len = 1
    for i in range(1, len(numbers)):
        if numbers[i] == numbers[i - 1]:
            cur_len += 1
            max_len = max(max_len, cur_len)
        else:
            cur_len = 1
    return max_len


# 26
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# пройти по массиву и посчитать, сколько чисел являются простыми
# она использует вспомогательную is_prime(x) для проверки простоты каждого элемента, и складывает все такие случаи в итоговое количество
def twentysix(numbers: list) -> int:
    return sum(1 for x in numbers if is_prime(x))


# 27
def twentyseven(strings: list) -> list:
    return [s == s[::-1] for s in strings]


# 28
def twentyeight(numbers: list) -> int:
    def all_even_digits(num: int) -> bool:
        return all(int(d) % 2 == 0 for d in str(abs(num)))  # abs на случай отрицательных
    return sum(x for x in numbers if all_even_digits(x))


# 29
import random
import string

def twentynine(existing: set, count: int = 300000) -> list:
    # символы: цифры + заглавные буквы
    chars = string.digits + string.ascii_uppercase
    result = set()
    while len(result) < count:
        candidate = ''.join(random.choices(chars, k=4))
        # запрет на начало с "01" и "07"
        if candidate.startswith(("01", "07")):
            continue
        # исключаем дубликаты
        if candidate not in existing and candidate not in result:
            result.add(candidate)
    return list(result)