import turtle

def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        size /= 3.0

        koch_curve(t, order - 1, size)  # 1. Прямо
        t.left(60)
        koch_curve(t, order - 1, size)  # 2. Вгору (виступ)
        t.right(120)
        koch_curve(t, order - 1, size)  # 3. Вниз (виступ)
        t.left(60)
        koch_curve(t, order - 1, size)  # 4. Прямо

def draw_snowflake(t, order, size):
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)  # Поворот на 120 градусів для формування трикутника

def main():
    screen = turtle.Screen()
    screen.title("Fractal: Koch Snowflake")
    screen.bgcolor("white")

    try:
        user_input = screen.textinput("Setting", "Enter recursion depth (0-5):")
        if user_input is None: return  # Якщо натиснуто Cancel
        order = int(user_input)

        if order < 0:
            print("Recursion depth must be greater than 0")
            return
    except ValueError:
        print("Please enter number.")
        return

    t = turtle.Turtle()
    t.speed(0)
    t.penup()

    size = 300
    t.goto(-size / 2, size / 3)
    t.pendown()
    t.color("blue")

    draw_snowflake(t, order, size)

    t.hideturtle()
    screen.mainloop()

if __name__ == "__main__":
    main()