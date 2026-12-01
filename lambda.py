# numbers = [1, 2, 3, 4, 5, 6]
# result = list(map(lambda x: x**2, numbers))
# print(result)


#Q1. Create a lambda function to add 10 to a given number.
# number = int(input("Enter the number: "))
# add = lambda number : number + 10

# print(add(number))


#Q2. Create a lambda function to multiply a given number by 5.
# input = 4
# multi = lambda input : input*5
# print(multi(input))



#Q3. Create a lambda function to check whether a number is positive or negative.
# input = int(input("Enter the number: "))
# check = lambda input : "positive" if input>0 else "negative"
# print(check(input))


#Q5. Use map() and lambda to add 5 to every element.

numbers = [10, 20, 30, 40, 50]
add = list(map(lambda x : x+5, numbers))
print(add)






