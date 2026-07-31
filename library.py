import random


def gen_random_int(number: int, seed: int) -> list[int]:
    random.seed(seed)
   
    result = list(range(number))
    
    random.shuffle(result)
    
    return result


def create_string(array: list[int]) -> str:
    return ", ".join(str(num) for num in array) + "."


def my_sort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                # Swap the elements
                array[j], array[j + 1] = array[j + 1], array[j]
    return array




def new_sorting_algorithm(arr, key):
   
    if not isinstance(arr, list):
        raise TypeError("arr must be a list")

    def partition(a, low, high):
        pivot_value = a[high][key]
        i = low - 1
        for j in range(low, high):
            if a[j][key] <= pivot_value:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[high] = a[high], a[i + 1]
        return i + 1

    def _quick_sort(a, low, high):
        if low < high:
            p = partition(a, low, high)
            _quick_sort(a, low, p - 1)
            _quick_sort(a, p + 1, high)

    if len(arr) > 1:
        _quick_sort(arr, 0, len(arr) - 1)
    return arr




