import turtle as t

t.speed(5)
t.setup(800, 500)
t.bgcolor("white")

def kotak(warna, x, y, panjang, lebar):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    for i in range(2):
        t.forward(panjang)
        t.right(90)
        t.forward(lebar)
        t.right(90)
    t.end_fill()

# Bagian merah (atas)
kotak("red", -200, 100, 400, 100)

# Bagian putih (bawah)
kotak("white", -200, 0, 400, 100)

t.hideturtle()
t.done()
