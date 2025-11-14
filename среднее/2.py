def sum_odd_numbers(n):
    total = 0
    for i in range(1, n + 1, 2):
        total += i
    return total

N = int(input("Введите число: "))
result = sum_odd_numbers(N)
print(f"Сумма нечётных чисел до {N}: {result}")