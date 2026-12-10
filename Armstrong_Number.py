input_number = input("input number: ")
len_input = len(input_number)
place = 0
digits = []

for i in input_number:
    digits.append(int(input_number[place]))
    place = place + 1

total = 0
for j in digits:
    total = total + (j ** len_input)

if total == int(input_number):
    print(f"{input_number} is an Armstrong number!")
else:
    print(f"{input_number} is not an Armstrong number.")

