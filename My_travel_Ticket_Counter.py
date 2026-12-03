passenger_name = "Deven Patel"
destination = "Miami"
number_of_tickets = 1
ticket_price = 45.0
booking_confirmation = True

print()

print(passenger_name)
print(destination)
print(number_of_tickets)
print(ticket_price)
print(booking_confirmation)

print(type(passenger_name))
print(type(ticket_price))
print(type(number_of_tickets))
print(type(booking_confirmation))

print()

Total_ticket_cost = number_of_tickets * ticket_price
print(Total_ticket_cost)

Total_ticket_cost = Total_ticket_cost * 0.90
print(f"DISCOUNT OF 10% OFF FOUND TOTAL PRICE IS NOW {Total_ticket_cost}")

print("DOUBLE THE TICKET PRICE", ticket_price * 2)
print("HALF THE TICKET PRICE", ticket_price / 2)

print()

print("IS TICKET PRICE UNDER 50 DOLLARS", ticket_price < 50)
print("ARE THERE MORE THAN TWO TICKETS", number_of_tickets > 2)
print("IS THE DESTINATION ORLANDO", destination == "Orlando")
print("IS THE FINAL COST MORE THAN 45 DOLLARS", Total_ticket_cost > 45)

print()

travel_message = passenger_name + " IS TRAVELLING TO " + destination
print(travel_message)

print("DESTINATION IN UPPERCASE", destination.upper())
print("PASSENGER NAME IN LOWERCASE", passenger_name.lower())

print("FIRST LETTER OF DESTINATION", destination[0])

print("WHAT IS THE LENGTH OF THE PASSENGER NAME", len(passenger_name))

print()

morning_ticket_price = 60
evening_ticket_price = 90

print("BEFORE SWAPPING")
print(morning_ticket_price)
print(evening_ticket_price)

morning_ticket_price, evening_ticket_price = evening_ticket_price, morning_ticket_price

print("AFTER SWAPPING")
print(morning_ticket_price)
print(evening_ticket_price)

print()

print("================================")
print("TRAVEL TICKET SUMMARY")
print("================================")

print("PASSENGER", passenger_name)
print("DESTINATION", destination)
print("NUMBER OF TICKETS", number_of_tickets)
print("FINAL COST", Total_ticket_cost)
print("BOOKING CONFIRMED", booking_confirmation)