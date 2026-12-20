city = input("what city do you live in?")
temp = float(input("what is the temperature in"))

if temp > 90:
    print("stay inside it is very hot today")
elif temp > 70:
    print("the weather is nice outside you do not need a jacket")
elif temp > 50:
    print ("the weather is slightly chilly you may need a jacket")
elif temp > 30:
    print ("it is very cold outside you need a jacket")
elif temp > 10:
    print ("it is cold outside make sure to wear a jacket, gloves, and a hat")
else:
    print ("Do not go outside it is very cold you may get sick")



import datetime
import calendar

apples = datetime.datetime.now()
print("apples are in raw format", apples)
print (apples.day)
print (apples.month)
print (apples.year)



print(apples.strftime("%drd-%m-%Y"))



d=datetime.date.today()
print("date class ", d)
dt=datetime.datetime.now()
print("datetime class ", dt)

print(calendar.month(apples.year, apples.month))



secret = 50
if secret == 100:
    print("Excellent")
elif secret < 75:
    print ("Awesome")
else:
    print ('Super')