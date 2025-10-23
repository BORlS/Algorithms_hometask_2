# Файл для объявления классов списка, очереди, стека и свойственных им методов, используемых при решении ДЗ.

# Структура каждого узла:
class Node_one_way_list:
    def __init__(self,
                 data=None):
        self.data = data # int, str, ...
        self.next = None # Node_one_way_list

    # Геттеры и сеттеры:
    def get_data(self):
        return self.data
    def get_next(self):
        return self.next
    def set_next(self, __next):
        self.next = __next

# Список в общем виде:
class LinkedList:
    def __init__(self,
                 head=None,
                 tail=None,
                 size=None):
        self.head = head # Node_one_way_list
        self.tail = tail # Node_one_way_list
        self.size = size # int

    # Геттеры и сеттеры:
    def get_head(self):
        return self.head
    def get_tail(self):
        return self.tail
    def get_size(self):
        return self.size
    def set_head(self, __head):
        self.head = __head
    def set_tail(self, __tail):
        self.tail = __tail
    def set_size(self, __size):
        self.size = __size
    def increase_size_by(self, value):
        self.set_size(self.get_size() + value)

    # Вставка в конец списка:
    def append_back(self, data):
        new_node = Node_one_way_list(data)
        head = self.get_head()
        if head is None:
            head = new_node
            return None
        cur_node = head
        while cur_node.get_next() is not None:
            cur_node = cur_node.get_next()
        self.increase_size_by(1)
        self.set_tail(new_node)
        cur_node.set_next(new_node)

    # Печать списка:
    def print_list(self):
        head = self.get_head()
        cur_node = head
        output = ''
        while cur_node is not None:
            output += str(cur_node.get_data())
            if cur_node.get_next():
                output += ' -> '
            cur_node = cur_node.get_next()
        print(output)
def mass_to_list(mass_1):
    node_head = Node_one_way_list(mass_1[0])
    list = LinkedList(head=node_head,
                      tail=node_head,
                      size=1)
    for _i in range(1, len(mass_1)):
        list.append_back(mass_1[_i])
    return list

# Очередь:
class Node_for_queue:
    def __init__(self, __data=None):
        self.data = __data
        self.next = None
        self.prev = None
    # Геттеры и сеттеры:
    def get_data(self):
        return self.data
    def get_next(self):
        return self.next
    def get_prev(self):
        return self.prev
    def set_next(self, __next):
        self.next = __next
    def set_prev(self, __prev):
        self.prev = __prev

class Queue:
    def __init__(self):
        self.head = Node_for_queue()
        self.tail = Node_for_queue()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0
    def get_size(self):
        return self.size
    def push(self, value):
        new_node = Node_for_queue(value)
        new_node.next = self.head.next
        new_node.prev = self.head
        self.head.next.prev = new_node
        self.head.next = new_node
        self.size += 1
    def pop(self):
        if self.head.next == self.tail:
            return None
        pop_result = self.tail.prev
        self.tail.prev = pop_result.prev
        pop_result.prev.next = pop_result.next
        pop_result.next = None
        pop_result.prev = None
        self.size -= 1
        return pop_result.data
    def peek(self):
        return self.tail.prev.data

class Stack:
    def __init__(self):
        self.top = None
    def push(self, data):
        new_node = Node_one_way_list(data)
        if not self.top:
            self.top = new_node
            return
        new_node.next = self.top
        self.top = new_node
    def pop(self):
        if not self.top:
            return None
        top = self.top
        if self.top.next is not None:
            self.top = self.top.next
        else:
            self.top = None
        return top.get_data()


