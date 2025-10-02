import turtle

t = turtle.Turtle()
t.speed(0)
t.color("blue")
turtle.bgcolor("black")

size = 1
for i in range(100):
    t.forward(size)
    t.right(144)  
    size += 5     

t.hideturtle()
turtle.done()
