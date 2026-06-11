from graphics import *

def button_clicked(point, x1, y1, x2, y2):
    x = point.getX()
    y = point.getY()

    if x >= x1 and x <= x2 and y >= y1 and y <= y2:
        return True
    else:
        return False

def main():
    win = GraphWin("Button Click Program", 500, 300)

    button = Rectangle(Point(180, 100), Point(320, 160))
    button.setFill("lightgray")
    button.draw(win)

    label = Text(Point(250, 130), "Click Me")
    label.draw(win)

    message = Text(Point(250, 220), "")
    message.draw(win)

    for i in range(10):
        click = win.getMouse()

        if button_clicked(click, 180, 100, 320, 160):
            message.setText("Button was clicked.")
        else:
            message.setText("Button was not clicked.")

    win.getMouse()
    win.close()

main()
