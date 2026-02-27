import turtle

t = turtle.Turtle()
t.speed(3)

# ==============================
# FUNCTION PERSEGI PANJANG
# ==============================
def persegi_panjang(x, y, panjang, lebar, warna):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    for i in range(2):
        t.forward(panjang)
        t.right(90)
        t.forward(lebar)
        t.right(90)
    t.end_fill()

# ==============================
# FUNCTION SEGITIGA
# ==============================
def segitiga(x, y, sisi, warna):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    for i in range(3):
        t.forward(sisi)
        t.left(120)
    t.end_fill()

# ==============================
# FUNCTION TRAPESIUM (RAPI)
# ==============================
def trapesium(x, y, alas_bawah, alas_atas, tinggi, warna):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    
    selisih = (alas_bawah - alas_atas) / 2
    
    t.forward(alas_bawah)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(alas_atas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    
    t.end_fill()

# ==============================
# FUNCTION JAJAR GENJANG (SIMETRIS)
# ==============================
def jajar_genjang(x, y, panjang, tinggi, sudut, warna):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    
    t.forward(panjang)
    t.left(sudut)
    t.forward(tinggi)
    t.left(180 - sudut)
    t.forward(panjang)
    t.left(sudut)
    t.forward(tinggi)
    
    t.end_fill()

# ==============================
# FUNCTION BELAH KETUPAT (DIAMOND)
# ==============================
def belah_ketupat(x, y, sisi, warna):
    t.penup()
    t.goto(x, y)
    t.setheading(45)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    
    for i in range(4):
        t.forward(sisi)
        t.left(90)
    
    t.end_fill()

# ==============================
# FUNCTION SEGILIMA (REGULER)
# ==============================
def segilima(x, y, sisi, warna):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    
    for i in range(5):
        t.forward(sisi)
        t.left(72)   # 360/5
    
    t.end_fill()

# ==============================
# PEMANGGILAN FUNCTION
# ==============================

persegi_panjang(-350, 200, 150, 80, "red")
segitiga(-100, 200, 100, "yellow")
trapesium(150, 200, 160, 100, 70, "green")
jajar_genjang(-350, -50, 150, 80, 60, "blue")
belah_ketupat(-100, -50, 100, "orange")
segilima(150, -50, 100, "purple")

turtle.done()