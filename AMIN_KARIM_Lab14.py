def counting_sort(arr, MIN, MAX):
    range_size = MAX - MIN + 1
    count = [0] * range_size

    for num in arr:
        count[num - MIN] += 1

    sorted_arr = []
    for i in range(range_size):
        sorted_arr.extend([i + MIN] * count[i])

    return sorted_arr
