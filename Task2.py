import turtle


def koch_curve(t, length, level):
    if level == 0:
        t.forward(length)
        return
    segment = length / 3
    koch_curve(t, segment, level - 1)
    t.left(60)
    koch_curve(t, segment, level - 1)
    t.right(120)
    koch_curve(t, segment, level - 1)
    t.left(60)
    koch_curve(t, segment, level - 1)


def draw_snowflake(level, length):
    screen = turtle.Screen()
    screen.title("Сніжинка Коха")
    screen.setup(width=800, height=600)
    screen.tracer(0, 0)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.goto(-length / 2, length / 3)
    t.pendown()

    for _ in range(3):
        koch_curve(t, length, level)
        t.right(120)

    screen.update()
    screen.mainloop()


def main():
    try:
        level = int(input("Введіть рівень рекурсії: ").strip())
    except ValueError:
        print("Некоректний рівень. Використано 0.")
        level = 0

    if level < 0:
        print("Рівень не може бути від'ємним. Використано 0.")
        level = 0
    elif level > 6:
        print("Рівень завеликий для turtle. Використано 6.")
        level = 6

    draw_snowflake(level, length=300)


if __name__ == "__main__":
    main()
