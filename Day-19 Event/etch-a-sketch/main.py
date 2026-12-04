#w- for forward, s- for backward, 
#a- for Counter-clockwise, d- for clockwise, c- for clear, e- for exit
from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

tim.shape("turtle")
tim.color("red")
tim.speed("fastest")

def move_forwards():
		tim.forward(10)

def move_backward():
		tim.backward(10)

def turn_counter_clockwise():
		tim.left(10)

def turn_clockwise():
		tim.right(10)

def clear():
		tim.clear()
		tim.penup()
		tim.home()
		tim.pendown()

screen.listen()
screen.onkey(move_forwards, "w")
screen.onkey(move_backward, "s")
screen.onkey(turn_counter_clockwise, "a")
screen.onkey(turn_clockwise, "d")
screen.onkey(clear, "c")
screen.exitonclick()