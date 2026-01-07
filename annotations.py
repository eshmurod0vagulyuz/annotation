# Uyga vazifa

# 1
def multiply(a: int|float , b:int|float) -> int|float:
    """
    multiply two numbers
    :param a: any integer or float number
    :param b:any integer or float number
    :return:any integer or float number
    """
    return a * b


# 2
def repeat_string(s: str, times: int) -> str:
    """
    repeat string several times
    :param s: any string
    :param times: how many times to repeat
    :return: repeated string
    """
    return s * times

# 3
def get_even_numbers(numbers:list[int|float]) -> list[int|float]:
    """
    get even numbers
    :param numbers:any list,
    :return:list of even numbers
    """
    return [n for n in numbers if n % 2 == 0]


# 4
def find_min_max(numbers:list[int|float]) -> tuple[int|float|None, int|float|None]:
    """
    find min and max numbers
    :param numbers: list of numbers
    :return: tuple of min and max numbers or none
    """
    if not numbers:
        return None, None
    return min(numbers), max(numbers)


# 5
def concatenate_strings(strings:list[str]) -> str:
    """
    concatenate strings
    :param strings: list of strings
    :return: any string
    """
    return " ".join(strings)


# 6
def square_dict(numbers:dict) -> dict:
    """
    square the value of the dictionary,
    :param numbers: dictionary,
    :return: dictionary
    """
    return {k: v ** 2 for k, v in numbers.items()}


# 7
def reverse_list(items:list[int|float|str]) -> list[int|float|str]:
    """
    reverse a list of numbers
    :param items: any list,
    :return: any list
    """
    return items[::-1]


# 8
def count_occurrences(items:list, value) -> int:
    """
    count the occurrences of value
    :param items:list of elements
    :param value:value to count
    :return:number of occurrences
    """
    return items.count(value)


# 9
def flatten_list_of_lists(lists: list[list]) -> list:
    """
    flattens list of lists into a single list,
    :param lists: list of lists
    :return: flattened list
    """
    return [item for sublist in lists for item in sublist]


# 10
def divide(a: float, b: float) -> float|None:
    """
    divides a by b
    :param a: dividend
    :param b: divisor
    :return: result or None if division by zero
    """
    if b == 0:
        return None
    return a / b