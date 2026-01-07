# 1
def greet(name:str, age:int):
    """
    return name and age
    :param name:
    :param age:
    :return:
    """
    return f"Hello {name}, you are {age} years old"


# 2
def add_numbers(a:int, b:int)->int:
    """
    add two numbers
    :param a:
    :param b:
    :return:
    """
    return a + b


# 3
def get_user_info()->dict:
    """
    get user information
    :return:
    """
    return {"name": "Alice", "age": 25}


# 4
def sum_list(numbers: list[int])->int:
    """
    sum of the numbers in the list
    :param numbers:
    :return:
    """
    total = 0
    for n in numbers:
        total += n
    return total


# 5
def find_max(numbers: list[int])->int:
    """
    find the max number in the list
    :param numbers:
    :return:
    """
    if not numbers:
        return None
    return max(numbers)


# 6
def is_even(n: int) -> bool:
    """
    check if n is even
    :param n:
    :return:
    """
    return n % 2 == 0


# 7
def merge_dicts(d1:dict, d2: dict)->dict:
    """
    merge two dict
    :param d1:
    :param d2:
    :return:
    """
    result = d1.copy()
    result.update(d2)
    return result


#8
def filter_positive(numbers: list[int])->list[int]:
    """
    filter positive numbers
    :param numbers:
    :return:
    """
    return [n for n in numbers if n > 0]


# 9
def get_full_name(first_name:str, last_name:str)->str:
    """
    get full name
    :param first_name:
    :param last_name:
    :return:
    """
    return f"{first_name} {last_name}"


# 10
def average(numbers: list[int])->int:
    """
    average numbers
    :param numbers:
    :return:
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
