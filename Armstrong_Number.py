input_number = input("input number: ") #1276
len_input = len(input_number)
digits = []   #{1,2,7,6}


for i in input_number:  #982
    digits.append(int(i))


total = 0
for j in digits:
    total = total + (j ** len_input)

if total == int(input_number):
    print(f"{input_number} is an Armstrong number!")
else:
    print(f"{input_number} is not an Armstrong number.")



