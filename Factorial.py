def factorial(number):
    if number == 0:
        return 1
    else:
        return (number * (factorial(number -1)))
    

factorial_input = int(input("choose number"))
print(factorial(factorial_input))