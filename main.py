import random
import turtle
turtle.colormode(255)

color_list = [(229, 228, 227), (226, 224, 225), (198, 175, 119), (125, 36, 23), (187, 157, 50), (170, 104, 56),
              (5, 56, 83), (201, 216, 205), (109, 67, 85), (39, 35, 34), (223, 224, 227), (84, 141, 61),
              (20, 122, 175), (111, 161, 176), (75, 38, 48), (8, 67, 47), (65, 154, 134), (132, 41, 43),
              (184, 98, 81), (183, 180, 181)]
# import colorgram
# Extract 6 colors from an image.
# colors = colorgram.extract("image.jpg", 20)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     rgb_colors.append(new_color)
#
# print(rgb_colors)

from turtle import Turtle,Screen
timmy = Turtle()
timmy.penup()
timmy.hideturtle()
timmy.speed(0)

timmy.setheading(225)
timmy.forward(300)
timmy.setheading(0)

number_of_dots = 100

def draw_hist_line():
    for dot_count in range(1, number_of_dots + 1):
        timmy.dot(20)
        timmy.color(random.choice(color_list))
        timmy.forward(50)

        if dot_count % 10 == 0:
            timmy.setheading(90)
            timmy.forward(50)
            timmy.setheading(180)
            timmy.forward(500)
            timmy.setheading(0)

draw_hist_line()





screen = Screen()
screen.exitonclick()