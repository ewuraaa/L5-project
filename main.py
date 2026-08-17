import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("colour loop")

artist = turtle.Turtle()
artist.speed("fastest")
artist.hideturtle()
artist.pensize(2)

def draw_petal(size, colour):
    artist.color(colour)
    artist.begin_fill()

    for _ in range(2):
        artist.circle(size, 70)
        artist.left(140)

    artist.end_fill()

colours = ["yellow", "teal", "purple", "pink", "brown"]

for i in range(36):
    draw_petal(90, colours[i % len(colours)])
    artist.right(10)

artist.penup()
artist.goto(0, -30)
artist.pendown()

artist.color("white")
artist.begin_fill()
artist.circles(30)
artist.end_fill()

turtle.done()