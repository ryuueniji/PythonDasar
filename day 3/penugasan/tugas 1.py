import turtle

t = turtle.Turtle()
t.speed(3)

# ==============================
# PERSEGI PANJANG
# ==============================
t.penup()
t.goto(-300, 150)
t.pendown()
for i in range(2):
    t.forward(150)
    t.right(90)
    t.forward(80)
    t.right(90)

# ==============================
# SEGITIGA
# ==============================
t.penup()
t.goto(-100, 150)
t.pendown()
for i in range(3):
    t.forward(100)
    t.left(120)

# ==============================
# TRAPESIUM (lebih rapi)
# ==============================
t.penup()
t.goto(100, 150)
t.pendown()

t.forward(140)      # alas bawah
t.left(120)
t.forward(60)       # sisi kiri
t.left(60)
t.forward(80)       # sisi atas
t.left(60)
t.forward(60)       # sisi kanan
t.left(120)

# ==============================
# JAJAR GENJANG (rapi & sejajar)
# ==============================
t.penup()
t.goto(-300, -50)
t.setheading(0)
t.pendown()

t.forward(140)
t.left(60)
t.forward(80)
t.left(120)
t.forward(140)
t.left(60)
t.forward(80)

# ==============================
# BELAH KETUPAT (simetris)
# ==============================
t.penup()
t.goto(-50, -50)
t.setheading(45)  # sudut awal supaya diamond
t.pendown()

for i in range(4):
    t.forward(100)
    t.left(90)

turtle.done()