""" Написать функцию, которая получает на вход список кортежей,
содержащих информацию о товарах (например, название, цена, количество и т. д.),
и возвращает новый список, отсортированный по убыванию цены.
Пример ввода:
[(apple, 2.5), (banana, 3.5), (orange, 1.5)]
Пример вывода:
[(banana, 3.5), (apple, 2.5), (orange, 1.5)]"""

def sorted_fruit(fruit_tuple):

    return sorted(fruit_tuple, key= lambda x: x[1], reverse=True)

print(sorted_fruit([('apple', 2.5), ('banana', 3.5), ('orange', 1.5)]))

