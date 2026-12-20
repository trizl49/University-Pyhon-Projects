import turtle

t = turtle.Turtle()
t.pensize(4)
t.speed(3)

# T
t.color('blue')
t.penup()
t.goto(-20, 80)
t.pendown()
t.goto(-120, 80)
t.penup()
t.goto(-70, 80)
t.pendown()
t.goto(-70, -80)

# M
t.color('green')
t.penup()
t.goto(20, -80)
t.pendown()
t.goto(20, 80)
t.goto(60, 20)
t.goto(100, 80)
t.goto(100, -80)




turtle.done()