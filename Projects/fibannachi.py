
def checker(number):
    if number == 0:
        return 0
    elif number == 1:
        return 1
    else:
        return(checker(number-1)+checker(number-2))
print(checker(6))

user_input = int(input("what is your number"))
print(checker(user_input))