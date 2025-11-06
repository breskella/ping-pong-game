import turtle

def play_game():
    window = turtle.Screen()
    window.title("🏓 Ping Pong Game by Breskella")
    window.bgcolor("green")
    window.setup(width=800, height=600)
    window.tracer(0)

    score_a = 0
    score_b = 0

    # paddles
    paddle_a = turtle.Turtle()
    paddle_a.speed(0)
    paddle_a.shape("square")
    paddle_a.color("red")
    paddle_a.shapesize(stretch_wid=5, stretch_len=1)
    paddle_a.penup()
    paddle_a.goto(-350, 0)

    paddle_b = turtle.Turtle()
    paddle_b.speed(0)
    paddle_b.shape("square")
    paddle_b.color("blue")
    paddle_b.shapesize(stretch_wid=5, stretch_len=1)
    paddle_b.penup()
    paddle_b.goto(350, 0)

    # ball
    ball = turtle.Turtle()
    ball.speed(0)
    ball.shape("circle")
    ball.color("white")
    ball.penup()
    ball.goto(0, 0)
    ball.dx = 0.25
    ball.dy = 0.25

    # pen
    pen = turtle.Turtle()
    pen.speed(0)
    pen.color("white")
    pen.penup()
    pen.hideturtle()
    pen.goto(0, 260)
    pen.write("Player A: 0    Player B: 0", align="center", font=("Courier", 20, "bold"))

    # movement functions
    def paddle_a_up():
        y = paddle_a.ycor()
        if y < 250:
            paddle_a.sety(y + 20)

    def paddle_a_down():
        y = paddle_a.ycor()
        if y > -240:
            paddle_a.sety(y - 20)

    def paddle_b_up():
        y = paddle_b.ycor()
        if y < 250:
            paddle_b.sety(y + 20)

    def paddle_b_down():
        y = paddle_b.ycor()
        if y > -240:
            paddle_b.sety(y - 20)

    # key bindings
    window.listen()
    window.onkeypress(paddle_a_up, "w")
    window.onkeypress(paddle_a_down, "s")
    window.onkeypress(paddle_b_up, "Up")
    window.onkeypress(paddle_b_down, "Down")

    # main loop
    game_on = True
    while game_on:
        window.update()

        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)

        # border check
        if ball.ycor() > 290:
            ball.sety(290)
            ball.dy *= -1

        if ball.ycor() < -290:
            ball.sety(-290)
            ball.dy *= -1

        # scoring
        if ball.xcor() < -390:
            ball.goto(0, 0)
            ball.dx *= -1
            score_b += 1
            pen.clear()
            pen.write(f"Player A: {score_a}    Player B: {score_b}", align="center", font=("Courier", 20, "bold"))

        if ball.xcor() > 390:
            ball.goto(0, 0)
            ball.dx *= -1
            score_a += 1
            pen.clear()
            pen.write(f"Player A: {score_a}    Player B: {score_b}", align="center", font=("Courier", 20, "bold"))

        # paddle collisions
        if (ball.xcor() < -340 and ball.xcor() > -350) and (paddle_a.ycor() + 50 > ball.ycor() > paddle_a.ycor() - 50):
            ball.setx(-340)
            ball.dx *= -1

        if (ball.xcor() > 340 and ball.xcor() < 350) and (paddle_b.ycor() + 50 > ball.ycor() > paddle_b.ycor() - 50):
            ball.setx(340)
            ball.dx *= -1

        # win check
        if score_a == 5 or score_b == 5:
            winner = "Player A" if score_a == 5 else "Player B"
            pen.goto(0, 0)
            pen.color("yellow")
            pen.write(f"🏆 {winner} Wins! 🏆", align="center", font=("Courier", 30, "bold"))
            game_on = False

    # ask to replay
    replay = window.textinput("Play Again?", "Do you want to play again? (y/n): ")
    if replay and replay.lower() == "y":
        window.clearscreen()
        play_game()
    else:
        window.bye()
        print("👋 Thanks for playing Ping Pong, Breskella!")

# run the game
play_game()
