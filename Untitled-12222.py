def reverse_words(words_list):
    return words_list[::-1]

words = input("Введіть слова через пробіл: ").split()
reversed_list = reverse_words(words)
print("Зворотний порядок:", reversed_list)
