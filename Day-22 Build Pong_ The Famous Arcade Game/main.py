#create the pong game window
#setup the screen
from turtle import Screen
import time

screen = Screen()
screen.title("Pong Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)


screen.exitonclick()  # exit the game when the user clicks on the screen