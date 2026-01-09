sample_array = [5, 8, 16, 10, 3, 1, 4]

def selection_sort(array):
    result = list(array)

    for index in range(len(result)):
        smallest = index
        for scan in range(index + 1, len(result)):
            if result[scan] < result[smallest]:
                smallest = scan
        result[index], result[smallest] = result[smallest], result[index]

    return result


def bubble_sort_optimized(array):
    result = list(array)
    n = len(result)

    for pass_num in range(n - 1):
        swapped = False
        for i in range(n - pass_num - 1):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True

        if not swapped:
            break

    return result


print("Unsorted array:", sample_array)
print("Selection Sort output:", selection_sort(sample_array))
print("Optimized Bubble Sort output:", bubble_sort_optimized(sample_array))
