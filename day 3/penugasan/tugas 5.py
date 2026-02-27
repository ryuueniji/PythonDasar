import turtle

t = turtle.Turtle()
t.speed(3)
t.width(3)

# Posisikan ke tengah
t.penup()
t.goto(0, -50)
t.setheading(0)
t.pendown()

# Warna garis hitam dan isi kuning
t.color("black", "yellow")
t.begin_fill()

# Menggambar bintang
for i in range(5):
    t.forward(200)
    t.right(144)   # Sudut khusus bintang

t.end_fill()

turtle.done()