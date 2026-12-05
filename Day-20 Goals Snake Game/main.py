#1, screen setup and create snake body
from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")

#create 3 turtle and position them to form the snake body
starting_positions = [(0, 0), (-20, 0), (-40, 0)]
#segments = []

for position in starting_positions:
		new_segment = Turtle("square")
		new_segment.color("white")
		#new_segment.penup()
		new_segment.goto(position)
		#segments.append(new_segment)

screen.exitonclick()