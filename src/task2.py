
"""Написать функцию, которая получает на вход список строк и
возвращает новый список, содержащий только уникальные строки.
Пример ввода:
['apple', 'banana', 'orange', 'apple']
Пример вывода:
['apple', 'banana', 'orange']"""

def unik_string (list_string):
    new_list =[]
    for elem in list_string:
        if elem not in new_list:
          new_list.append(elem)

    return new_list

# return list(set(my_list)

print(unik_string(['apple', 'banana', 'orange', 'apple']))
