for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    if number % 3 == 0:
        print("Fizz")
    if number % 5 == 0:
        print("Buzz")
    else:
        print([number])

#In this the above code we have the bug which is (if number % 3 == 0 or number % 5 == 0:). so to be print if the number is divisibly by 3 and 5 it should be add and instead of or*.