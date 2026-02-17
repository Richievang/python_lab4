import turtle
import jupyturtle

def draw_star(t, x, y, size):
    """Draws a star at the given (x, y) position."""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("white")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)  # 144 degrees is the angle to form a star
    t.end_fill()

import random

def draw_sky(t, num_stars):
    """Draws a starry sky with the given number of stars."""
    for _ in range(num_stars):
        x = random.randint(-300, 300)
        y = random.randint(50, 300)
        size = random.randint(10, 30)
        draw_star(t, x, y, size)

def draw_circle(t, radius):
    """Draws a circle with the given radius."""
    t.circle(radius)

def draw_polygon(t, sides, length):
    """Draws a regular polygon with a given number of sides and side length."""
    angle = 360 / sides
    for _ in range(sides):
        t.forward(length)
        t.left(angle)


def draw_pumpkin(t, x, y, radius):
    """Draws a pumpkin with the stem correctly positioned at the top."""
    # Draw Pumpkin Body
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor("orange")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

    # Draw Stem at the top (y + 2*radius)
    t.penup()
    t.goto(x, y + (radius * 2))
    t.pendown()
    t.fillcolor("green")
    t.begin_fill()
    t.setheading(90)  # Point up
    for _ in range(2):
        t.forward(radius // 2)
        t.left(90)
        t.forward(radius // 5)
        t.left(90)
    t.end_fill()


def draw_mouth(t, x, y, width):
    """Draws a closed zigzag mouth."""
    t.penup()
    t.goto(x, y)
    t.setheading(60)  # Ensure mouth is horizontal
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    # Top of mouth
    for _ in range(5):
        t.forward(width // 5)
        t.right(120)
        t.forward(width // 5)
        t.left(120)
    # Close the shape
    t.goto(x, y)
    t.end_fill()

def draw_eye(t, x, y, size):
    """Draws one triangular eye at the given (x, y) position."""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.setheading(4)
    t.fillcolor("yellow")
    t.begin_fill()
    draw_polygon(t, 3, size)
    t.end_fill()

# Create a turtle object
t = turtle.Turtle()

# Hide the turtle and set speed
t.speed(10)  # 1 is slow, 10 is fast, 0 is instant
t.hideturtle()

# Create a window to draw in
# Create a new turtle screen and set its background color
screen = turtle.Screen()
screen.bgcolor("white")
# Set the width and height of the screen
screen.setup(width=600, height=600)
# Clear the screen
t.clear()

# The stars
draw_star(t, -100, 150, 30)
draw_star(t, 100, 180, 20)

draw_pumpkin(t, -150, -250, 100)
draw_eye(t, -190, -160, 30)
draw_eye(t, -110, -160, 30)
draw_mouth(t, -190, -200, 80)

# Pumpkin 2
draw_pumpkin(t, 0, -250, 80)
draw_eye(t, -20, -170, 25)
draw_eye(t, 20, -170, 25)
draw_mouth(t, -30, -210, 60)

# Pumpkin 3
draw_pumpkin(t, 200, -250, 100)
draw_eye(t, 110, -160, 30)
draw_eye(t, 190, -160, 30)
draw_mouth(t, 110, -200, 80)

# Draw the night sky above the pumpkins
draw_sky(t, 30)

# Close the turtle graphics window when clicked
turtle.exitonclick()