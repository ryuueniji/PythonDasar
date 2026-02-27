import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.width(3)

screen = turtle.Screen()
screen.bgcolor("black")

# ==============================
# LINGKARAN LUAR & DALAM
# ==============================
def lingkaran(radius, warna):
    t.penup()
    t.goto(0, -radius)
    t.setheading(0)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

lingkaran(170, "white")
lingkaran(140, "#2f3e75")

# ==============================
# TOMBOL ATAS
# ==============================
t.penup()
t.goto(0, 120)
t.pendown()
t.color("white", "black")
t.begin_fill()
t.circle(20)
t.end_fill()

# Ring efek tekan
t.penup()
t.goto(0, 115)
t.pendown()
t.color("white")
t.circle(28)

# ==============================
# JARI TELUNJUK
# ==============================
t.penup()
t.goto(-12, -20)
t.setheading(90)
t.pendown()

t.color("white", "red")
t.begin_fill()

# Sisi kiri jari (naik)
t.forward(130)

# Ujung jari melengkung
t.circle(12, 180)

# Turun sisi kanan
t.forward(130)

# Tutup bawah
t.goto(-12, -20)

t.end_fill()

# ==============================
# TELAPAK TANGAN
# ==============================
t.penup()
t.goto(-45, -20)
t.pendown()
t.begin_fill()

t.goto(45, -20)
t.goto(45, 40)
t.goto(25, 60)
t.goto(-25, 60)
t.goto(-45, 40)
t.goto(-45, -20)

t.end_fill()

# Outline ulang biar tegas
t.color("white")
t.penup()
t.goto(-12, -20)
t.setheading(90)
t.pendown()
t.forward(130)
t.circle(12, 180)
t.forward(130)

turtle.done()