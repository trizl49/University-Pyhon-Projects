import turtle
turtle.speed(0)

turtle.penup()
turtle.goto(-100,-100)
turtle.pendown()

# Earth
turtle.color('blue')
for side_number in range(360):
    turtle.forward(2)
    turtle.left(1)

turtle.penup()
turtle.goto(200,200)
turtle.pendown()

# Moon
turtle.color('grey')
for side_number in range(360):
    turtle.forward(0.5)
    turtle.left(1)

# Stars
turtle.color('black')

turtle.penup()
turtle.goto(100,-180)
turtle.pendown()
for side_number in range(5):
    turtle.forward(30)
    turtle.left(144)

turtle.penup()
turtle.goto(10, 90)
turtle.pendown()
for side_number in range(5):
    turtle.forward(20)
    turtle.left(144)

turtle.penup()
turtle.goto(-250, -190)
turtle.pendown()
for side_number in range(5):
    turtle.forward(20)
    turtle.left(144)

turtle.penup()
turtle.goto(220, 0)
turtle.pendown()
for side_number in range(5):
    turtle.forward(20)
    turtle.left(144)

turtle.penup()
turtle.goto(-220, 190)
turtle.pendown()
for side_number in range(5):
    turtle.forward(20)
    turtle.left(144)

turtle.done()