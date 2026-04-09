#Example of simple function in python
def square(x):
    return x*x
x=int(input("Enter the value to be squared: "))
y=square(x)
print(y)

#Another example of functions in python
def multiply_numbers(first_num, second_num):
    return first_num*second_num

first_num=int(input("Enter first number to be multiplied:"))
second_num=int(input("Enter second number to be multiplied:"))
mul=multiply_numbers(second_num, first_num)
print(mul)

#Lambda - use it when there is a need for anonymous function
# lambda arguments: expression
test_mod = lambda first_num, second_num: second_num%first_num
print(test_mod(first_num,second_num))

#Lambda with built-in functions map, filter, sorted
#lambda with sorted
students=[{'name':'Akash','roll':19},
          {'name':'Regina','roll':22},
          {'name':'Elina','roll':24}]
students = sorted(students, key=lambda x:x["name"])
print(students)

students=[('Akash',19),
          ('Regina',22),
          ('Elina',24)]
students = sorted(students, key=lambda x:x[0])
print(students)

#lambda with filter
age=[10,12,11,15,28,18,20]
adults = list(filter(lambda x: x>18, age))
print(adults)

#lambda with map
numbers = [1,5,10,15,20]
squared = list(map(lambda x: x*x, numbers))
print(squared)

#lambda with if condition in different lines
max_val = lambda a,b: a if a>b else b
print(max_val(5,10))