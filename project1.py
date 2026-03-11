'''
Project 
CS110
Brayden Lambert
'''
from turtle import *

#Setup 
speed(10)
bgcolor("black")
pensize(1)
hideturtle()

#variable for star size
Size = 50

#draw star definition
def draw_star(x, y, size, col):
    penup()
    goto(x, y)
    setheading(0)
    pendown()
    color(col)
    begin_fill()
    for i in range(5):
        forward(size)
        right(144) 
    end_fill()
    penup()

# making many stars
draw_star(-200, 200, 30, "yellow")
draw_star(-100, 150, 20, "yellow")
draw_star(0, 180, 25, "yellow")
draw_star(100, 220, 15, "yellow")
draw_star(150, 100, 35, "yellow")
draw_star(-150, 50, 40, "yellow")
draw_star(50, 50, 20, "yellow")

# Making the perspective from the horizon of earth
R = 700 * 0.75 
penup()
goto(0, -2 * R)  
pendown()
if R > 50: 
    color("darkblue")  
else:
    color("orange")
begin_fill()
circle(R)          
end_fill()
penup()

#Draw a Moon 
penup()
goto(200,150)
pendown()
color("lightgrey")
begin_fill()
circle(50)
end_fill()
     
done()