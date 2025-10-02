import turtle

# setup screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Beautiful Flower Pattern")

#Create turtle
pen = turtle.Turtle()
pen.speed(0)  
pen.color("Pink")
pen.pensize(2)

# draw flower petals
for i in range(36):      
    pen.color("Pink")
    pen.circle(120, 60)  
    pen.left(120)
    pen.circle(120, 60)
    pen.left(10)          

# draw flower center
pen.penup()
pen.goto(0, -40)
pen.pendown()
pen.color("blue")
pen.begin_fill()
pen.circle(40)
pen.end_fill()

# draw stem
pen.penup()
pen.goto(0, -40)
pen.setheading(-90)  
pen.pendown()
pen.color("green")
pen.pensize(10)
pen.forward(200)

# draw leaf 
pen.penup()
pen.backward(100)     
pen.pendown()
pen.left(45)
pen.pensize(3)
pen.begin_fill()
pen.color("lightgreen")
pen.circle(50, 90)
pen.left(90)
pen.circle(50, 90)
pen.end_fill()

pen.hideturtle()
screen.mainloop()
