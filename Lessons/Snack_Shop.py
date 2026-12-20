store_name = "Devens Snack Shop"
snack_name = "chips"
quantity = 10
price = 3
discount_code = "abc"
price_2 = 5
print(price)
print(price_2)


price_temp = price
price = price_2 
price_2 = price_temp

print(price)
print(price_2)

print (f"{store_name}, {snack_name}, {quantity}, (price)")
print (f"{type(store_name)}, {type(snack_name)}, {type(quantity)}, {type(price)}")
print (len(store_name))
print (snack_name + " "+store_name[0])

print(f"welcome to {store_name}")
buy_quantity = int(input("How many would you like to buy "))
if buy_quantity > quantity:
    print("YOU HAVE ORDERD TO MANY MUST BE LOWER THAN", quantity)
else:
    total_price = buy_quantity * price
    print("your total is",  buy_quantity * price)
    input_discount_code = input("do you have a discount code if not put NO ")

    if input_discount_code == discount_code:
        print("your total value after discount is", (buy_quantity * price)-2)
    elif input_discount_code == "NO":
        print("Alright your final total is", buy_quantity * price)
    elif input_discount_code != discount_code:
        print("INCORRECT DISCOUNT CODE")



