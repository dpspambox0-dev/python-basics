import datetime

name = input("what is your name ")
mood = input("how are you feeling today happy/sad/tired/stressed/excited ").lower()
energy = int(input("enter your energy level from 1 - 10 "))
advice = ""

if energy >= 9:
    advice = "you seem to not be tired at all try to finish some work"

elif energy > 7:
    advice = "you seem to be a little tired try to do something that doesnt take the entire day so that you can find some time to relax"

elif energy > 5:
    advice = "you seem to be somewhat tired try to finish a few small tasks and take breaks in between"

elif energy > 3:
    advice = "you seem to be pretty tired focus on only the most important tasks and give yourself time to rest"

elif energy > 1:
    advice = "you seem to be very tired take a break and avoid doing too much work today"

else:
    advice = "you seem to have very little energy today focus on resting and taking care of yourself"

if mood == "happy":
    mood_comment = "Glad you are having a good day!"

elif mood == "sad":
    mood_comment = "Hope your day gets better!"

elif mood == "tired":
    mood_comment = "Maybe you should get some rest."

elif mood == "stressed":
    mood_comment = "Take a break and relax."

elif mood == "excited":
    mood_comment = "That is good! Enjoy your day."

else:
    mood_comment = "That mood is not listed."

apples = datetime.datetime.now()
today = apples.strftime("%A %B %d %Y at %I %M %p")

print("DAILY MOOD SUMMARY")
print("Name: ", name)
print("your mood comment is: ", mood_comment)
print("your energy level is: ", energy)
print("time", today)
print(advice)
