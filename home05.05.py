import turtle

tur = turtle.Turtle()
turtle.bgcolor('light blue')

tur.penup()

tur.fillcolor('yellow')
tur.speed(10)

tur.goto(0, -100)

tur.pendown()

with tur.fill():
    tur.forward(100)
    tur.left(90)
    tur.forward(125)
    tur.left(90)
    tur.forward(200)
    tur.left(90)
    tur.forward(125)
    tur.left(90)
    tur.forward(100)

tur.penup()

tur.left(90)
tur.forward(125)

tur.pendown()

tur.fillcolor('red')

with tur.fill():
    tur.left(90)
    tur.forward(125)
    tur.right(135)
    tur.forward(180)
    tur.right(90)
    tur.forward(180)
    tur.right(135)
    tur.forward(100)


turtle.mainloop()