
import random


def bubble_sort(numbers):
    n = len(numbers)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if numbers[j] > numbers[j + 1]:
                # numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                temp = numbers[j]
                numbers[j] = numbers[j + 1]
                numbers[j + 1] = temp

                swapped = True

        if not swapped:
            break

    return numbers


_list = random.sample(range(1, 101), 10)
print(bubble_sort(_list))
