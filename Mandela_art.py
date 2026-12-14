import turtle
pen = turtle.Turtle() 
screen = turtle.Screen()
screen.setup(width = 1000, height = 1000)
pen.pendown
screen.bgcolor("black")
screen.title("Deven`s Screen")
pen.hideturtle()
pen.speed("fast")
pen.color("white")




for i in range(100):
    pen.forward(90)
    pen.right(91)
pen.penup()
pen.goto(-50,-50)
pen.pendown()


pen.begin_fill()
for j in range(5):
    pen.forward(130)
    pen.right(144)
pen.end_fill()
