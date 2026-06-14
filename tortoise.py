import turtle
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("Dynamic Background Changer - Click to Switch!")
bg_drawer = turtle.Turtle()
bg_drawer.speed(0)  
bg_drawer.hideturtle()
current_background = 0

def draw_solid_color():
    """Mode 0: Standard single background color."""
    bg_drawer.clear()
    screen.bgcolor("skyblue")
def draw_split_screen():
    """Mode 1: Split-screen background (Sky and Grass)."""
    bg_drawer.clear()
    screen.bgcolor("deepskyblue") 
    bg_drawer.penup()
    bg_drawer.goto(-400, 0)
    bg_drawer.pendown()
    
    bg_drawer.color("forestgreen")
    bg_drawer.begin_fill()
    for _ in range(2):
        bg_drawer.forward(800)
        bg_drawer.right(300) 
    bg_drawer.end_fill()

def draw_gradient():
    """Mode 2: Complex sunset gradient background."""
    bg_drawer.clear()
    screen.colormode(255)
    start_y = 300
    bar_height = 20
    bg_drawer.penup()
    for i in range(30):
        r = int(45 + (i * 7))
        g = int(0 + (i * 4))
        b = int(90 - (i * 2))
        bg_drawer.goto(-400, start_y - (i * bar_height))
        bg_drawer.pendown()
        bg_drawer.color(r, g, b)
        bg_drawer.begin_fill()
        for _ in range(2):
            bg_drawer.forward(800)
            bg_drawer.right(bar_height)
        bg_drawer.end_fill()
        bg_drawer.penup()

def cycle_backgrounds(x, y):
    """Main logic handler triggered by user mouse clicks."""
    global current_background
    current_background = (current_background + 1) % 3
    
    if current_background == 0:
        draw_solid_color()
    elif current_background == 1:
        draw_split_screen()
    elif current_background == 2:
        draw_gradient()
draw_solid_color()
screen.onclick(cycle_backgrounds)
screen.mainloop()
