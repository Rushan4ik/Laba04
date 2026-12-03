"""Реализация алгоритма Евклида
    Содержит итеративную и рекурсивную функции
    для вычисления наибольшего общего делителя
    На вход подается два числа: num1 и num2
    На выходе получаем: НОД(num1, num2)
    """


def gcd_recursive(num1: int, num2: int) -> int:
    """Вычисление НОД двух целых чисел рекурсивным методом"""
    if type(num1) is not int or type(num2) is not int:
        raise TypeError("На вход функции должны подаваться целые числа")
    num1, num2 = abs(num1), abs(num2)
    if num1 == 0 and num2 == 0: return 0

    if num2 == 0: return num1

    return gcd_recursive(num2, num1%num2)

def gcd_iterative(num1: int, num2: int) -> int:
    """Вычисление НОД двух целых чисел итеративным методом"""
    if type(num1) is not int or type(num2) is not int:
        raise TypeError("На вход функции должны подаваться целые числа")
    
    if num1 == 0 and num2 == 0: return 0
    num1, num2 = abs(num1), abs(num2)

    while num2 != 0:
        num1, num2 = num2, num1%num2
    return num1
