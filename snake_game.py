import turtle
import time
import random

delay = 0.1  # Delay between movements of the snake

# Score
score = 0
high_score = 0

# Set up the screen
wn = turtle.Screen()
wn.title("Snake Game by GNAFA")
wn.bgcolor("green")
wn.setup(width=600, height=600)
wn.tracer(0)  # Turns off the screen updates or turns off the animation

# Snake head
head = turtle.Turtle()
head.speed(0)  # Sets the animation speed to the maximum
head.shape("square")
head.color("black")
head.penup()
head.goto(0, 0)  # Start position of the snake head
head.direction = "stop"  # Initial direction of the snake

# Snake Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)  # Start position of the food

segments = []  # List to keep track of the snake's body segments

# Pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0 High Score: 0", align="center", font=("Courier", 24, "normal"))

# Functions to control the snake's movement
def go_up():
    if head.direction != "down":  # Prevent the snake from moving in the opposite direction
        head.direction = "up"

def go_down():
    if head.direction != "up":  # Prevent the snake from moving in the opposite direction
        head.direction = "down"

def go_left():
    if head.direction != "right":  # Prevent the snake from moving in the opposite direction
        head.direction = "left"

def go_right():
    if head.direction != "left":  # Prevent the snake from moving in the opposite direction
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# keyboard bindings
wn.listen()  # Listens for keyboard input
wn.onkeypress(go_up, "w")  # When 'w' is pressed, call the go_up function
wn.onkeypress(go_down, "s")  # When 's' is pressed, call the go_down function
wn.onkeypress(go_left, "a")  # When 'a' is pressed, call the go_left function
wn.onkeypress(go_right, "d")  # When 'd' is pressed, call the go_right function

# Main game loop
while True:
    wn.update()
    time.sleep(delay)  # Pause the game for a short period to control the speed of the snake
    
    # Check for a collision with the border
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1)  # Pause for 1 second
        head.goto(0, 0)
        
        # Hide the segments
        for segment in segments:
            segment.goto(1000, 1000)
        
        # clear the segments list
        segments.clear()  
        delay = 0.1
        
        # Reset the score
        score = 0
        pen.clear()
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

    
    # Check if the snake has eaten the food
    if head.distance(food) < 20:  
        # Move the food to a random position
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x, y)
        
        # Create a new segment for the snake's body
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)  # Add the new segment to the list of segments
        
        # shorten the delay to increase the speed of the snake
        delay -= 0.001
    
        # Increase the score
        score += 10
        if score > high_score:
            high_score = score
        pen.clear()
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    
    # move the end segments first in reverse order
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)
        
    # Move segment 0 to where the head is
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)
    
    move()  # Move the snake in the current direction
    
    # Check for head collision with the body segments
    for segment in segments:
        if segment.distance(head) < 20:  # Check for collision with the snake's body
            time.sleep(1)
            head.goto(0, 0)
            
            # Hide the segments
            for segment in segments:
                segment.goto(1000, 1000)
            
            segments.clear()  # Clear the segments list
            delay = 0.1
            
            # Reset the score
            score = 0
            pen.clear()
            pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    
wn.mainloop()  # Keeps the window open until it is closed by the user