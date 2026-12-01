#Find the second-largest element in an array.


arr = [1,6,3,4,5]

largest = arr[0]
second_largest = arr[0]

for i in range(len(arr)):
    if arr[i] > largest:
        second_largest = largest
        largest = arr[i]

    elif arr[i] > second_largest and arr[i] < largest:
        second_largest = arr[i]


print( second_largest)

