import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colour Loop Artwork")

pen = turtle.Turtle()
pen.speed("fastest")
pen.hideturtle()
pen.pensize(2)

def draw_petal(size, colour):
    pen.color(colour)
    pen.begin_fill()

    for _ in range(2):
        pen.circle(size, 60)
        pen.left(120)

    pen.end_fill()

colours = ["red", "orange", "yellow", "lime", "cyan", "blue", "magenta"]

for i in range(36):
    draw_petal(90, colours[i % len(colours)])
    pen.right(10)

pen.penup()
pen.goto(0, -25)
pen.pendown()

pen.color("white")
pen.begin_fill()
pen.circle(25)
pen.end_fill()

turtle.done()
