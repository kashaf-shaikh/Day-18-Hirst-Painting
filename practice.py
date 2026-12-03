# from turtle import Turtle,Screen
#
# timmy = Turtle()
#
# timmy.shape("turtle")
# timmy.color("red")
# timmy.penup()
# timmy.forward(100)
# timmy.pendown()
# timmy.forward(100)
import turtle
# from turtle import Turtle,Screen
#TODO 1 : Draw a circle.

# timmy = Turtle()
# for _ in range(4):
#     timmy.forward(100)
#     timmy.right(90)

#TODO 2: Draw a Dashed Line.

# timmy = Turtle()
# for _ in range(10):
#     timmy.forward(10)
#     timmy.penup()
#     timmy.forward(10)
#     timmy.pendown()
# print(timmy.pen())

#TODO 3: Drawing Different Shapes.

# import random
# timmy = Turtle()
# list_of_colors = ["red","blue","orange","yellow","green","cyan","lawn green","dark red"]
# number_of_sides = 3
#
# while number_of_sides != 10:
#     tilt_angle = int(360 / number_of_sides)
#     color_of_turtle = random.choice(list_of_colors)
#     timmy.color(color_of_turtle)
#     for _ in range(number_of_sides):
#         timmy.forward(100)
#         timmy.right(tilt_angle)
#     number_of_sides += 1


#TODO 4: Draw a Random Walk.

# import random
# timmy = Turtle()
# timmy.pensize(10)
# timmy.speed("normal")
# list_of_colors = ["red","blue","orange","yellow","green","cyan","lawn green","dark red"]
# tutle_angle = [0,90,180,270]
# color_of_turtle = random.choice(list_of_colors)
#
# while True:
#     color_of_turtle = random.choice(list_of_colors)
#     timmy.color(color_of_turtle)
#     timmy.forward(20)
#     timmy.setheading(random.choice(tutle_angle))

# TODO 4: Draw a Random Walk.
#TODO 5: Generate Random Color Using RGB.

# from turtle import Turtle
# import random
# turtle.colormode(255)
# timmy = Turtle()
# timmy.pensize(10)
# timmy.speed("normal")
# tutle_angle = [0,90,180,270]
#
# def random_color():
#     r = random.randint(0,255)
#     b = random.randint(0, 255)
#     g = random.randint(0, 255)
#     color = (r,b,g)
#     return color
# while True:
#     timmy.color(random_color())
#     timmy.forward(20)
#     timmy.setheading(random.choice(tutle_angle))






#TODO 6: Draw a Spirograph:

from turtle import Turtle,Screen
import random
timmy = Turtle()
timmy.speed(0)
angle_of_rotation = 360
list_of_colors = ["red","blue","orange","yellow","green","cyan","lawn green","dark red"]

def draw_spirograph(size_of_gaps):
    for _ in range(int(360/size_of_gaps)):
        timmy.circle(100)
        timmy.color(random.choice(list_of_colors))
        current_heading = int(timmy.heading())
        timmy.setheading(size_of_gaps + current_heading)

draw_spirograph(6)











screen = Screen()
screen.exitonclick()