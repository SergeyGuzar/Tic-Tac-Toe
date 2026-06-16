import turtle
pen = turtle.Turtle()
screen = turtle.Screen()
#pen
pen.pensize(5)
pen.hideturtle()
pen.shape("turtle")
pen.speed(0)

#screen
screen.listen()
screen.title("Tic-Tac-Toe")
screen.bgcolor("light grey")
#field
x = -150
pen.penup()
pen.goto(-150, 150)
pen.pendown()
def field():
    y = 150
    for i in range(3):
        pen.penup()
        pen.goto(-150, y)
        pen.pendown()
        for i in range(3):
            for i in range(4):
                pen.forward(100)
                pen.right(90)
            pen.forward(100)
        y -=100
field()
#circle
def draw_circle(x, y):
    pen.color("green")
    pen.penup()
    pen.goto(x + 50, y - 90)
    pen.pendown()
    pen.circle(40)
#cross
def draw_cross(x, y):
    pen.color("red")
    pen.penup()
    pen.goto(x + 10, y - 10)
    pen.pendown()
    pen.goto(x + 90, y - 90)
    pen.penup()
    pen.goto(x + 90, y - 10)
    pen.pendown()
    pen.goto(x + 10, y - 90)

change_move = ["cross"]
busy = [
    0, 0, 0,
    0, 0, 0,
    0, 0, 0
]

def draw():
    pen.color("black")
    pen.penup()
    pen.goto(-80, 250)
    pen.pendown()
    pen.write(arg = "DRAW", font = ("Arial", 40))
    game[0] = False

def check_win(object):
    x_1 = -150
    y_1 = 150
    win = False
    if busy[0] == object and busy[1] == object and busy[2] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1, y_1 - 50)
        pen.pendown()
        pen.goto(x_1 + 300, y_1 - 50)
    elif busy[0] == object and busy[3] == object and busy[6] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1 + 50, y_1)
        pen.pendown()
        pen.goto(x_1 + 50, y_1 - 300)
    elif busy[0] == object and busy[4] == object and busy[8] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1, y_1)
        pen.pendown()
        pen.goto(x_1 + 300, y_1 - 300)
    elif busy[1] == object and busy[4] == object and busy[7] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1 + 150, y_1)
        pen.pendown()
        pen.goto(x_1 + 150, y_1 - 300)
    elif busy[2] == object and busy[5] == object and busy[8] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1 + 250, y_1)
        pen.pendown()
        pen.goto(x_1 + 250, y_1 - 300)
    elif busy[2] == object and busy[4] == object and busy[6] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1 + 300, y_1)
        pen.pendown()
        pen.goto(x_1, y_1 - 300)
    elif busy[3] == object and busy[4] == object and busy[5] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1, y_1 - 150)
        pen.pendown()
        pen.goto(x_1 + 300, y_1 - 150)
    elif busy[6] == object and busy[7] == object and busy[8] == object:
        pen.color("black")
        win = True
        game[0] = False
        pen.pensize(3)
        pen.penup()
        pen.goto(x_1, y_1 - 250)
        pen.pendown()
        pen.goto(x_1 + 300, y_1 - 250)
    if busy[0] == object and busy[2] == object and busy[4] == object and busy[6] == object and busy[8] == object:
        pen.color("black")
        pen.pensize(3)
        win = True
        game[0] = False
        pen.penup()
        pen.goto(x_1, y_1)
        pen.pendown()
        pen.goto(x_1 + 300, y_1 - 300)
        pen.penup()
        pen.goto(x_1 + 300, y_1)
        pen.pendown()
        pen.goto(x_1, y_1 - 300)
    if win:
        pen.penup()
        pen.goto(0, 220)
        pen.pendown()
        pen.write(arg = f"{object} Win", font = ("Arial", 40), align = "center")
    if attempt[0] >= 9 and win == False:
        draw()
game = [True]
attempt = [0]
     
def click(x,y):
    if game[0] == True:
        if -150 <= x <= -50:
            cell_x = -150
            index = 0
        elif -50 <= x <= 50:
            cell_x = -50
            index = 1
        elif 50 <= x <= 150:
            cell_x = 50
            index = 2
        if 150 >= y >= 50:
            cell_y = 150
        elif 50 >= y >= -50:
            cell_y = 50 
            index += 3
        elif -50 >= y >= -150:
            cell_y = -50
            index += 6
        if busy[index] == 0:
            if change_move[0] == "cross":
                draw_cross(cell_x, cell_y)
                change_move[0] = "circle"
                busy[index] = "Cross"
                attempt[0] += 1
                check_win(object = "Cross")
            elif change_move[0] == "circle":
                draw_circle(cell_x, cell_y)
                change_move[0] = "cross"
                busy[index] = "Circle"
                attempt[0] += 1
                check_win(object = "Circle")
screen.onclick(click)
turtle.mainloop()