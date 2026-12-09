numbers = list(map(int, input("Введіть числа через пробіл: ").split()))
odd_numbers = [num for num in numbers if num % 2 != 0]
print("Список без парних елементів:", odd_numbers)
