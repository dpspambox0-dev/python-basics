def add_number(number):
    if number == 0: # always add a base case
        return 0
    elif number == 1:
        return 1
    else:
        return(number + add_number(number-1))#dont forget to add ontop of itself






print(add_number(3))