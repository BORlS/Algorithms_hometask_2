# Задача 5.
# Является ли одна строка исходной для другой.

from source import Queue

# Объявление функций:
# Метод первый, сложность линейная, требуется доп. аллокация памяти:
def isSubsequence_1(a, b):
    q = Queue()
    for el in a:
        q.push(el)
    for el in b:
        if q.peek() == el:
            q.pop()
    return q.size == 0

# Метод второй (двух указателей), сложность линейная, не трубуется доп. аллокация:
def isSubsequence_2(a, b):
    i, j = 0, 0
    while (i < len(a)) and (j < len(b)):
        if a[i] == b[j]:
            i += 1
        j += 1
    return i == len(a)

# Применение функции:
# a = 'af'
a = 'abd'
b = 'uabqd'
answer_1 = isSubsequence_1(a, b)
answer_2 = isSubsequence_2(a, b)
print('Является ли строка "', a, '" подпоследовательностью строки "', b, '"?', sep='')
print('Ответ функции №1:', answer_1)
print('Ответ функции №2:', answer_2)
