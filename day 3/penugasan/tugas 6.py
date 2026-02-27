import turtle
import math

def draw_filled_circle(t, x, y, radius, color, outline_color="black", pensize=2):
    t.penup()
    t.goto(x, y - radius)
    t.setheading(0)
    t.pendown()
    t.pensize(pensize)
    t.pencolor(outline_color)
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_text_arc(t, text, radius, start_angle, direction, font_size=12):
    # Menghitung jarak antar huruf agar melingkar sempurna
    angle_extent = 160 # Rentang derajat teks
    char_spacing = angle_extent / (len(text) - 1)
    
    for i, char in enumerate(text):
        angle = start_angle + (i * char_spacing * direction)
        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))
        
        t.penup()
        t.goto(x, y)
        # Mengatur rotasi huruf agar menghadap ke pusat atau keluar
        if direction == -1: # Teks atas
            t.setheading(angle - 90)
        else: # Teks bawah
            t.setheading(angle + 90)
            
        t.forward(-font_size) # Penyesuaian posisi vertikal huruf
        t.pendown()
        t.write(char, align="center", font=("Arial", font_size, "bold"))

def draw_star(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

def draw_hand(t):
    # Menggambar bagian telapak dan jari tangan merah
    t.penup()
    t.goto(-35, -50)
    t.setheading(90)
    t.pendown()
    t.fillcolor("#e31e24") # Merah cerah
    t.pencolor("white")
    t.pensize(4)
    t.begin_fill()
    
    # Sisi kiri telapak
    t.forward(50)
    # Jari telunjuk (yang menunjuk ke atas)
    t.forward(60)
    t.circle(-12, 180)
    t.forward(60)
    # Jari tengah
    t.left(180)
    t.circle(-11, 180)
    t.forward(45)
    # Jari manis
    t.left(180)
    t.circle(-11, 180)
    t.forward(40)
    # Jari kelingking
    t.left(180)
    t.circle(-11, 180)
    t.forward(65)
    # Dasar telapak
    t.right(90)
    t.forward(65)
    t.end_fill()

    # Garis putih pemisah di bawah
    t.penup()
    t.goto(-35, -65)
    t.setheading(0)
    t.pendown()
    t.pencolor("white")
    t.pensize(8)
    t.forward(75)

# --- Inisialisasi Screen ---
s = turtle.Screen()
s.setup(600, 600)
s.bgcolor("white")
t = turtle.Turtle()
t.speed(0)

# 1. Lingkaran luar hitam tipis
draw_filled_circle(t, 0, 0, 230, "white", "black", 3)

# 2. Lingkaran biru utama
draw_filled_circle(t, 0, 0, 180, "#1d3a8a", "white", 5)

# 3. Teks Atas
t.pencolor("black")
draw_text_arc(t, "SEKOLAH MENENGAH KEJURUAN", 205, 170, -1, 14)

# 4. Teks Bawah
draw_text_arc(t, "PRESTASI PRIMA", 205, 210, 1, 16)

# 5. Bintang di kiri dan kanan
draw_star(t, -215, -5, 20)
draw_star(t, 195, -5, 20)

# 6. Ikon tangan menunjuk
draw_hand(t)

# 7. Lingkaran target di ujung jari (efek klik)
draw_filled_circle(t, -23, 85, 20, "none", "black", 3)

t.hideturtle()
turtle.done()