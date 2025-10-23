# Задача 1.
# Проверить, является ли список циклическим.

from source import *
from copy import deepcopy

# Объявление функции:
def hasCycle(head):
    if (head is None) or (head.next is None):
        return False
    slow = head
    fast = head.next
    while(slow != fast):
        if (fast is None) or (fast.next is None):
            return False
        slow = slow.next
        fast = fast.next.next
    return True

# Применение функции:
def printer(bool):
    if bool is True:
        print('Список содержит цикл')
    elif bool is False:
        print('Список не содержит циклов')
    else:
        print('Передано некорректное значение')

# Создаём незацикленный список:
mass_temp = [11, 3, 8, 9, 6, 11, 16, 17]
list_not_looped = mass_to_list(mass_temp)

# Создаём зацикленный список:
list_looped = deepcopy(list_not_looped)
list_looped.tail.next = list_looped.head.next.next

# Проверяем списки:
print('Пример незацикленного списка:')
list_not_looped.print_list()
printer(hasCycle(list_not_looped.head))
print('')

print('Пример зацикленного списка:')
printer(hasCycle(list_looped.head))
