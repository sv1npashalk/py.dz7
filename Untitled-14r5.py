def get_below_average(numbers_list):
    if not numbers_list:
        return []
    average = sum(numbers_list) / len(numbers_list)
    return [num for num in numbers_list if num < average]

nums = list(map(int, input("Введіть числа через пробіл: ").split()))
result = get_below_average(nums)
print("Менші за середнє:", result)
