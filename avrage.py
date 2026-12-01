#Calculate the average of all array elements.

arr = [1,6,3,4,5]
sum = 0
count = 0

for i in range(len(arr)):
    sum = sum + arr[i]
    count += 1

average = sum/count
print(average)    