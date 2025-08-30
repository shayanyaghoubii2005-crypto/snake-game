import turtle
import time
import random

delay = 0.1
score = 0
high_score = 0

# پنجره بازی
wn = turtle.Screen()
wn.title("بازی مار")
wn.bgcolor("lightgreen")
wn.setup(width=600, height=600)
wn.tracer(0)

# سر مار
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0,0)
head.direction = "stop"

# غذا
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

segments = []

# حرکت مار
def go_up():
    if head.direction != "down":
        head.direction = "up"
def go_down():
    if head.direction != "up":
        head.direction = "down"
def go_left():
    if head.direction != "right":
        head.direction = "left"
def go_right():
    if head.direction != "left":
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

wn.listen()
wn.onkey(go_up, "Up")
wn.onkey(go_down, "Down")
wn.onkey(go_left, "Left")
wn.onkey(go_right, "Right")

# نمایش امتیاز
pen = turtle.Turtle()
pen.speed(0)
pen.color("blue")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("امتیاز: 0  رکورد: 0", align="center", font=("Courier", 24, "normal"))

# حلقه اصلی بازی
while True:
    wn.update()
    
    # برخورد با دیوار
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"
        
        # پاک کردن مار
        for segment in segments:
            segment.goto(1000,1000)
        segments.clear()
        score = 0
        pen.clear()
        pen.write("امتیاز: {}  رکورد: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    
    # خوردن غذا
    if head.distance(food) < 20:
        x = random.randint(-14,14)*20
        y = random.randint(-14,14)*20
        food.goto(x,y)
        
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)
        
        score += 10
        if score > high_score:
            high_score = score
        pen.clear()
        pen.write("امتیاز: {}  رکورد: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    
    # حرکت بخش‌های مار
    for i in range(len(segments)-1, 0, -1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x, y)
    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())
    
    move()
    
    # برخورد با خود
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"
            for segment in segments:
                segment.goto(1000,1000)
            segments.clear()
            score = 0
            pen.clear()
            pen.write("امتیاز: {}  رکورد: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    
    time.sleep(delay)

wn.mainloop()
