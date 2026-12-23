#step -01= create the pong game window and setup the screen
#step -02 =  create and move the paddles
from turtle import Turtle, Screen
import time
from paddle import Paddle
from ball import Ball

screen = Screen()
screen.title("Pong Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)  # turn off the screen updates for smoother animation

r_paddle = Paddle((350, 0))  # right paddle
l_paddle = Paddle((-350, 0))  # left paddle
ball = Ball()  # create the ball object

screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

game_is_on = True
while game_is_on:
		time.sleep(0.1)  # add a delay to control the speed of the game
		screen.update()  # update the screen manually
		ball.move()  # move the ball

screen.exitonclick()  # exit the game when the user clicks on the screen