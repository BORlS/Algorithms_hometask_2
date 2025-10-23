# Задача 4.
# Удаление элемента из односвязного списка.

from source import *

# Объявление функции:
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

def removeElements(head, val):
    dummy = ListNode(val)
    dummy.next = head
    prev = dummy
    cur = head
    while (cur is not None):
        if (cur.data == val):
            prev.next = cur.next
        else:
            prev = cur
        cur = cur.next
    return dummy.next

# Применение функции:
list_instance = mass_to_list([1, 2, 3, 4])
print('Исходный список:')
list_instance.print_list()
val = 2 # Удаляемое значение
new_head = removeElements(list_instance.head, val) # Удаляем значение val из списка, функция возвращает голову нового списка
list_new = LinkedList(new_head)
print('Список с удалённым значением "', val, '":', sep='')
list_new.print_list()

