import turtle

t = turtle.Turtle()
t.speed(5)
turtle.bgcolor("white")

# Fungsi menggambar lingkaran tanpa warna
def draw_circle(radius):
    t.circle(radius)

# Pindah ke posisi awal
t.penup()
t.goto(0, -100)
t.pendown()

# Badan utama buah (hanya outline)
t.color("black")
draw_circle(100)

# Pola spiral pada buah
for i in range(12):
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.right(30)
    t.circle(60, 180)

# Tangkai buah
t.penup()
t.goto(0, 100)
t.pendown()
t.width(3)
t.left(90)
t.forward(40)

# Daun sederhana (tanpa fill)
t.circle(20, 180)
t.left(90)
t.forward(20)

# Tulisan judul
t.penup()
t.goto(-80, -160)
t.pendown()
t.write("GOMU GOMU NO MI", font=("Arial", 14, "bold"))

t.hideturtle()
turtle.done()
