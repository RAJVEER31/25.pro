def reverse_array(arr):
    i = 0
    j = len(arr) - 1
    while i < j:
        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1
    return arr

print("enter the size of the array:")
n = int(input())
print("enter the elements of the array:")
array = []
for _ in range(n):
    element = int(input())
    array.append(element)
reversed_array = reverse_array(array)
print("Reversed array is:", reversed_array)