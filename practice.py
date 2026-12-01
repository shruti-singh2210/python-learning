#Find the sum of all elements in an array.

arr = [1,6,3,4,5]
sum = 0

for i in range(len(arr)):
    sum = sum +arr[i]

print(sum)


#Find the largest element in an array.
arr = [1,6,3,4,5]
largest = -1

for i in range(len(arr)):
    if(arr[i] > largest):
        largest = arr[i]

print(largest) 



#Find the smallest element in an array.
arr = [1,6,3,4,5]
smallest = arr[0]

for i in range(len(arr)):
    if(arr[i] < smallest):
        smallest = arr[i]

print(smallest)