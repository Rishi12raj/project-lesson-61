def longestoddevensubarray(arr):
    if not arr:
        return (0, [])

    max_length = 1
    current_length = 1
    max_start = 0
    max_end = 0
    current_start = 0
    n = len(arr)

    for i in range(1, n):
        if (arr[i] % 2 == 0 and arr[i-1] % 2 != 0) or \
           (arr[i] % 2 != 0 and arr[i-1] % 2 == 0):
            current_length += 1
            if current_length > max_length:
                max_length = current_length
                max_start = current_start
                max_end = i
        else:
            current_length = 1
            current_start = i
    longest_subarray = arr[max_start:max_end + 1]

    return (max_length, longest_subarray)
a = [6, 4, 9, 4, 7, 2, 3, 4, 2, 52]

length, subarray = longestoddevensubarray(a)

print("The array is: ",a)
print("The length of the longest alternating subarray is: ",length)
print("The longest alternating subarray elements are: ",subarray)
