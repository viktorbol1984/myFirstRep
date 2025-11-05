# вывод и особенности работы со строками
#print("hi",1.2,3, sep ='', end = '.')
#print("\n")
#print("\t         hi",1.2,3, sep ='')
#first string

#a = int(input('cin1'))
#a = 5 if 1==15 else 8
#print(a)

# цикли
# Цикл For
# i = "ф"
# print(i)
# for i in range(2, 5, 1):
#     print("El: ", i)
# print(i)

# word = 'Some text'
# for i in word:
#     print(i)


# a = 10
# while a > 0: 
#     a -= 1
#     if a == 0: 
#         print("found")
#         break
# else:
#     print("Not found")	

# массивы(list)
# nums = [5, 3, 2, 6.5]
# for el in nums:
#     print(el)

# фиксированный массив (tuple, кортежи)
# info = (4, 3)
# print(info[0])
# print(info[1])
# nums = [5, 6]
# data = tuple(nums)
# print(data)
# info = (4,) 4,


# соответствия (dict, словари)
# personperson = {'name': 'Alex', 'age': 15, 5: 12, True: 'False', (3, 5): 45}
# person[5] = 'Five'
# print(person[5])

# person1 = dict(name='Alex', age=15)
# print(person1['name'])

# for key, values in person.items():
#     print(key, values, sep=" - ")

# person = {'name': 'Alex', 'age': 15, 5: 12, True: 'False', (3, 5): 45}
# for el in person.items():
#     print(el[1])

# popitem() – видаляє останній єлемент;
# pop(key) – видаляє єлемент по його ключу;
# clear() – повністю очищає словник; 
# items() – дозволяє отримати пари: ключі та значення;
# values() – дозволяє отримати всі значення; 
# keys() – дозволяє отримати всі ключі.


# множества
# data = {'Alex', 'Bob', 6, True, 24.5, True, True, 6}
# # data[0] = 'bob'
# data.pop()
# # data.clear()
# data.add(5)
# data.update(['4', 6, 24.5])
# data.remove(6)
# print(data)

# nums = [5, 4, 6, 5, 3, 5, -1]
# res = set(nums)

# data = frozenset(['Alex', 'Bob', 6, True, 24.5, True, True, 6])
# print(data)


# функции, Возвращаем через return, прерываем через 
# def some_test():
# 	x = 23
# 	return x 

# Лямда функции
# multiple = lambda a, b: a * b
# multiple(7, 12)

# заглушки вместо тоды теперь привыкаем делать так
#  def my_function():
#         pass # Замените это на реальную логику позже


# Попытки, исключения
# try:
#     a = 10
#     b = int(input("Enter num: "))
#     print(a / b)
# except ValueError:
#     print("Ввели не число")
# except ZeroDivisionError:
#      print("Деление на ноль")
# except Exception:
#     print("Любая другая ошибка")
# else:
#     print("Попытка успешная")
# finally: # выполнится всегда
#     print("Finally") 

# Правильная работа с файлом, чтобы не было мемори лик
# try:
#     with open('text.txt', 'r', encoding='utf-8') as file:
#         print(file.read())
# except FileNotFoundError:
#     print("Файла нет")

# x = 23; num = 0 if x > 10 else 11; print(num)

# name = "Viktor" # тут может біть ваша реклама
# print('Hi, %s' % name)

# тестовое ответвление

