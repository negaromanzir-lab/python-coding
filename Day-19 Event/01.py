# passing the function as an argument to another function
def add(x, y):
		return x + y

def subtract(x, y):
		return x - y

def multiply(x, y):
		return x * y

def divide(x, y):
		return x / y

def calculator(func, a, b):
		return func(a, b)

result = calculator(add, 10, 5) # returns 15
print(result)
#this is in python high order function because we are passing a function as an argument to another function