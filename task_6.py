# Задача 6.
# Является ли слово палиндромом?

from source import Stack

# Объявление функций:
# С использованием стэка:
def isPalindrome_1(s):
    stack = Stack()
    for char in s:
        stack.push(char)
    for char in s:
        thrown = stack.pop()
        if (char != thrown):
            return False
    return True

# С использованием двух указателей:
def isPalindrome_2(s):
    left = 0
    right = len(s) - 1
    while (left < right):
        if (s[left] != s[right]):
            return False
        left += 1
        right -= 1
    return True

# Применение функции:
# s = 'abcba'
s = 'ljkfl'
answer_1 = isPalindrome_1(s)
answer_2 = isPalindrome_2(s)
print('Является ли строка "', s, '" палиндромом?', sep='')
print('Ответ функции №1:', answer_1)
print('Ответ функции №2:', answer_2)
