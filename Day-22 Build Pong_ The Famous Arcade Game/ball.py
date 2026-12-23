from turtle import Turtle

class Ball(Turtle):
		def __init__(self):
			super().__init__()
			self.shape("circle")
			self.penup()
			self.color("white")

		def move(self):
			new_x = self.xcor() + 10  # move the ball to the right by 10 units
			new_y = self.ycor() + 10  # move the ball up by 10 units
			self.goto(new_x, new_y)  # update the ball's position
