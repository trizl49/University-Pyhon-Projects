import turtle

turtle.penup()
turtle.goto(-330,-90)
turtle.pendown()

# Sun
turtle.color('yellow')
for side_number in range(180):
    turtle.forward(2)
    turtle.left(1)

# Mercury .circle(pixel-size)
turtle.penup()
turtle.goto(-180,20)
turtle.pendown()
turtle.color('orange')
turtle.circle(3)

# Venus
turtle.penup()
turtle.goto(-150,20)
turtle.pendown()
turtle.color('red')
turtle.circle(4)

# Earth
turtle.penup()
turtle.goto(-130,20)
turtle.pendown()
turtle.color('blue')
turtle.circle(5)

# Mars
turtle.penup()
turtle.goto(-100,20)
turtle.pendown()
turtle.color('red')
turtle.circle(3)

# Jupiter
turtle.penup()
turtle.goto(-30, 0)
turtle.left(180)
turtle.pendown()
turtle.color('orange')
for side_number in range(360):
    turtle.forward(0.5)
    turtle.left(1)

# Saturn
turtle.penup()
turtle.goto(-30, 0)
turtle.left(180)
turtle.pendown()
turtle.color('orange')
for side_number in range(360):
    turtle.forward(0.5)
    turtle.left(1)



turtle.done()