import turtle
import random

# Screen setup
screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Random Walk Turtle Art")
screen.colormode(255)

# Turtle setup
t = turtle.Turtle()
t.shape("circle")
t.speed(0)
t.pensize(15)

# Random RGB color
def random_color():
    return (random.randint(0,255), random.randint(0,255), random.randint(0,255))

# Directions
directions = [0, 90, 180, 270]

# Screen boundaries
WIDTH = 380
HEIGHT = 280

# Random walk
for _ in range(1000):
    t.color(random_color())
    t.setheading(random.choice(directions))

    # Predict next position
    x = t.xcor()
    y = t.ycor()

    if t.heading() == 0 and x > WIDTH:
        t.setheading(180)
    elif t.heading() == 180 and x < -WIDTH:
        t.setheading(0)
    elif t.heading() == 90 and y > HEIGHT:
        t.setheading(270)
    elif t.heading() == 270 and y < -HEIGHT:
        t.setheading(90)

    t.forward(20)

turtle.done()
