import turtle
import sys
from turtle import TurtleGraphicsError


def drawHeart():
    # Move to starting position
    pen.begin_fill()

    pen.left(50)
    pen.forward(133)

    pen.circle(50, 200)  # left curve
    pen.right(140)
    pen.circle(50, 200)  # right curve

    pen.forward(133)

    pen.end_fill()


def text(color="red"):
    pen.penup()
    pen.goto(-3, -80)  # move below the heart
    pen.pendown()
    pen.color("black")
    pen.write("I Love you ❤", align="center", font=("Arial", 16, "bold"))

    pen.penup()
    pen.goto(-3, -100)
    pen.pendown()
    pen.color(color)
    pen.write("-Logan", align="center", font=("arial", 16, "bold"))

def  usage():
    print("======================================")
    print("\033[32m" + "How to use this program: python3 Love.py <color>" +  "\033[0m")
    print("\033[32m" + "Example: python3 Love.py pink" + "\033[0m")
    print("======================================")
    sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 2 != "main.py":
        print("\033[31m" + "Uh oh, you typed too many inputs!" + "\033[0m" )
        print("This program is no that advanced silly goose!")
        usage()
    elif len(sys.argv) == 2:
        screen = turtle.Screen()
        try:
            pen = turtle.Turtle()
            pen.color(sys.argv[1])
        except TurtleGraphicsError:
            print("\033[31m" + f"The color: { sys.argv[1] } did not work :(" + "\033[0m")
            turtle.bye()
            sys.exit("\033[32m" + "Let me get you a new prompt =-=-=-=-=-=>" + "\033[0m")
        pen.pensize(3)
        drawHeart()
        text(color=sys.argv[1])
        screen.exitonclick()
    else:
        screen = turtle.Screen()
        pen = turtle.Turtle()
        pen.color("red")
        pen.pensize(3)
        drawHeart()
        text()
        screen.exitonclick()











