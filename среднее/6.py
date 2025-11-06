def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str  # добавляем символ в начало
    return reversed_str
s = input("Введите строку: ")
print(reverse_string(s))