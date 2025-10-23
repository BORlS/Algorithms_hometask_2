# Задача 2.
# Развернуть односвязный список.

from source import *

# Объявление функции:
def reverseLinkedList(head):
    prev = None
    current = head
    while (current is not None):
        next = current.next
        current.next = prev
        prev = current
        current = next
    head = prev
    return head

# Применение функции:
def printer(list, name):
    print(name, ':')
    list.print_list()

# Создание односвязного списка:
list_instance = mass_to_list([1, 2, 3, 4])
# Печать результата:
printer(list_instance, 'Исходный список')

# Разворот списка:
head_pointer = reverseLinkedList(list_instance.head)
list_instance_new = LinkedList(head=head_pointer,
                               tail=head_pointer,
                               size=list_instance.size)

# Печать результата:
printer(list_instance_new, 'Развернутый список')
