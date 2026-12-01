#Count the number of even and odd elements.

arr = [1,6,3,4,5]
even = 0
odd = 0

for i in range(len(arr)):
    
    if(arr[i]%2 == 0):
        even = even +1
    else:
        odd = odd +1

print(even)
print(odd)        
