import turtle

turtle.Screen().bgcolor("orange")

board = turtle.Turtle()

# triangle
board.forward(100)

board.left(120)
board.forward(100)

board.left(120)
board.forward(100)


#square
board.penup()
board.goto(45, 90)
board.pendown()


board.forward(100)
board.left(90)
board.forward(100)
board.left(90)
board.forward(100)
board.left(90)
board.forward(100)
board.left(90)
board.forward(100)
board.left(90)

turtle.done()

