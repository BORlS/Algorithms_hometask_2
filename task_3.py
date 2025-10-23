# Задача 3.
# Найти середину списка.

from source import *

# Объявление функции:
def middleNode(head):
    slow = head
    fast = head
    while (fast is not None) and (fast.next is not None):
        slow = slow.next
        fast = fast.next.next
    return slow

# Применение функции:
list_instance = mass_to_list([3, 8, 9, 6, 11, 16, 17])
print('Спиок:')
list_instance.print_list()
print('Серединой списка является элемент со значением:', middleNode(list_instance.head).data)
