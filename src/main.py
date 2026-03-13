"""Написать функцию, которая получает на вход список чисел и
 возвращает новый список, содержащий только числа, которые меньше среднего значения списка.
Пример ввода:
[1, 2, 3, 4, 5]
Пример вывода:
[1, 2]"""

def func_list_num (my_list):
    avg = sum(my_list) / len(my_list)
    # new_list =[]
    # for elem in my_list:
    #     if elem < avg:
    #         new_list.append(elem)
    #
    # return new_list

    return [elem for elem in my_list if elem < avg]
print(func_list_num([1, 2, 3, 4, 5, 6, 7, 8, 9]))



