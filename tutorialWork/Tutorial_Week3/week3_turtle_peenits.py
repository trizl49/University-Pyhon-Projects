import turtle
turtle.speed(20)

turtle.penup()
turtle.right(90)
turtle.forward(100)
turtle.left(90)
turtle.pendown()

for side_number in range(360):
    turtle.forward(1)
    turtle.left(1)

turtle.penup()
turtle.forward(115)
turtle.pendown()

for side_number in range(360):
    turtle.forward(1)
    turtle.left(1)

turtle.penup()
turtle.left(90)
turtle.forward(115)
turtle.pendown()

turtle.forward(200)

for side_number in range(180):
    turtle.forward(1)
    turtle.left(1)

turtle.forward(200)


turtle.done()