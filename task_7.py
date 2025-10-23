# Задание 7.
# Слияние двух отсортированных списков.

from source import *

# Объявление функции:
# Вариант с использованием списков:
def list_merger(list_1, list_2):
    # Устанавливаем указатели на начала списков:
    pointer_1 = list_1.head
    pointer_2 = list_2.head

    # Чтобы избежать неудобств со вставкой в начало списка, выбираем список с наименьшим первым значением:
    if (pointer_2.data < pointer_1.data):
        pointer_1, pointer_2 = pointer_2, pointer_1
        list_res = list_2
    else:
        list_res = list_1
    pointer_1_prev = None # Вспомогательная переменная, будет содержать информацию о
    # предыдущем элементе списка при итерации по нему (упрощает вставку нового элемента)

    # Объединение двух списков с использованием метода двух указателей:
    while (pointer_1 is not None) and (pointer_2 is not None):
        if pointer_2.data < pointer_1.data:
            tmp = pointer_2.next
            pointer_2.next = pointer_1_prev.next
            pointer_1_prev.next = pointer_2
            pointer_2 = tmp
        pointer_1_prev = pointer_1
        pointer_1 = pointer_1.next

    # Добавляем оставшиеся элементы в список:
    while (pointer_2 is not None):
        pointer_1_prev.next = pointer_2
        pointer_1_prev = pointer_1_prev.next
        pointer_2 = pointer_2.next
    return list_res

# Вариант с использованием массивов:
def mass_merger(mass_1, mass_2):
    i = j = 0
    while (i < len(mass_1)) and (j < len(mass_2)):
        if mass_2[j] <= mass_1[i]:
            mass_1.insert(i, mass_2[j])
            j += 1
        i += 1
    while (j < len(mass_2)):
        mass_1.append(mass_2[j])
        j += 1
    return mass_1


# Применение функции:
mass_1 = [1, 3, 6, 8]
mass_2 = [4, 7, 9, 11]
list_1 = mass_to_list(mass_1)
list_2 = mass_to_list(mass_2)

print('Массив №1:', mass_1)
print('Массив №2:', mass_2)
mass_new = mass_merger(mass_1, mass_2)
print('Результат слияния двух массивов:\n', mass_new, '\n')

print('Список №1:')
list_1.print_list()
print('Список №2:')
list_2.print_list()
print('Результат слияния двух списков:')
list_new = list_merger(list_1, list_2)
list_new.print_list()
