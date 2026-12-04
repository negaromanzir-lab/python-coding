#w- for forward, s- for backward, 
#a- for Counter-clockwise, d- for clockwise, c- for clear, e- for exit
from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

tim.shape("turtle")
tim.color("red")
tim.speed("fastest")

screen.listen()
screen.onkey(key="w", fun=lambda: tim.forward(10))
screen.onkey(key="s", fun=lambda: tim.backward(10))
screen.onkey(key="a", fun=lambda: tim.left(10))
screen.onkey(key="d", fun=lambda: tim.right(10))
screen.onkey(key="c", fun=lambda: tim.clear())
screen.onkey(key="e", fun=lambda: screen.bye())
screen.exitonclick()