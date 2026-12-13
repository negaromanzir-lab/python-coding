from turtle import Turtle

class Scoreboard(Turtle):
		def __init__(self):
				super().__init__()
				self.score = 0
				self.color("white")
				self.penup()
				self.goto(0, 270)  # Move the scoreboard to the top of the screen
				self.write(f"Score: {self.score}", align="center", font=("Arial", 24, "normal"))
				self.hideturtle()
				self.update_score()	# Display the initial score

		def update_score(self):
				self.write(f"Score: {self.score}", align="center", font=("Arial", 24, "normal"))

		def increase_score(self):
				self.score += 1
				self.clear()  # Clear the previous score
				self.update_score()  # Update the displayed score