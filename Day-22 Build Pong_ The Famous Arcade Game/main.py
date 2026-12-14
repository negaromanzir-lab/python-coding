#step -01= create the pong game window and setup the screen
#step -02 =  create and move the paddles
from turtle import Turtle, Screen
import time

screen = Screen()
screen.title("Pong Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)  # turn off the screen updates for smoother animation

paddle = Turtle()
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=5, stretch_len=1)
paddle.penup()
paddle.goto(350, 0)

def go_up():
		new_y = paddle.ycor() + 20
		paddle.goto(paddle.xcor(), new_y)

def go_down():
		new_y = paddle.ycor() - 20
		paddle.goto(paddle.xcor(), new_y)

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")

game_is_on = True
while game_is_on:
		screen.update()  # update the screen manually
		time.sleep(0.1)  # add a delay to control the speed of the game

screen.exitonclick()  # exit the game when the user clicks on the screen