import turtle

t = turtle.Turtle()
t.speed(5)
turtle.bgcolor("white")

# Fungsi menggambar lingkaran isi
def draw_circle(radius, color):
    t.begin_fill()
    t.fillcolor(color)
    t.circle(radius)
    t.end_fill()

# Pindah ke posisi awal
t.penup()
t.goto(0, -100)
t.pendown()

# Badan utama buah (warna ungu)
t.color("purple")
draw_circle(100, "purple")

# Pola spiral pada buah
t.color("darkviolet")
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
t.color("brown")
t.width(6)
t.left(90)
t.forward(40)

# Daun kecil
t.color("green")
t.begin_fill()
t.circle(20, 180)
t.left(90)
t.forward(20)
t.end_fill()

# Tulisan judul
t.penup()
t.goto(-80, -160)
t.pendown()
t.color("black")
t.write("GOMU GOMU NO MI", font=("Arial", 14, "bold"))

t.hideturtle()
turtle.done()
