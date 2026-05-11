import turtle

tur = turtle.Turtle()
tur.speed(10)

paws = int(input('Введите кол-во лап: '))

degrees = 360 // paws

for _ in range(paws):
    tur.forward(300)
    tur.stamp()
    tur.backward(300)
    tur.left(degrees)

turtle.mainloop()
