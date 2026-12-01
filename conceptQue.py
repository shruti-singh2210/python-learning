#Find all duplicate employee IDs.
employee_ids = [101, 102, 103, 101, 104, 102, 105]
seen = set()
duplicates = set()

for i in employee_ids:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)
print(list(duplicates))



#Print only unique employee IDs.
employee_ids = [101, 102, 103, 101, 104, 102, 105]
unique = set(employee_ids)

print(list(unique))



#Count how many times each employee ID occurs.
employee_ids = [101, 102, 103, 101, 104, 102, 105]
count = {}

for id in employee_ids:
    if id in count:
        count[id] += 1
    else:
        count[id] = 1

print(count)            


