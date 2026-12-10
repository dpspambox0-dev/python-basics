def additon (number_a,number_b):
    return (number_a + number_b)

def subtraction (number_a,number_b):
    return (number_a - number_b)

def multiplacation (number_a,number_b):
    return (number_a * number_b)

def division (number_a,number_b):
    return (number_a / number_b)



num_a = int(input("what is your first number"))
num_b = int(input("what is your second number"))
opp = input("what opperation do you want to do (+,-,*,/)")

if opp == "+":
    print(additon(num_a,num_b))
elif opp == "-":
    print(subtraction(num_a,num_b))
elif opp == "*":
    print(multiplacation(num_a,num_b))
elif opp == "/":
    print(division(num_a,num_b))
