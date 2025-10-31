import tkinter as tk
import time
import math
import random
import winsound  

root = tk.Tk()
root.title("Analog Clock")
root.attributes("-fullscreen", True)
root.configure(bg="black")
root.bind("<Escape>", lambda e: root.destroy())

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

canvas = tk.Canvas(root, width=screen_width, height=screen_height, bg="black", highlightthickness=0)
canvas.pack()

center_x = screen_width // 2
center_y = screen_height // 2
radius = min(screen_width, screen_height) // 3

number_colors = [
    "#FF0000", "#FF7F00", "#FFFF00", "#7FFF00", "#00FF00", "#00FF7F",
    "#00FFFF", "#007FFF", "#0000FF", "#7F00FF", "#FF00FF", "#FF007F"
]

num_butterflies = 50
butterflies = []
for _ in range(num_butterflies):
    angle = random.uniform(0, 2*math.pi)
    dist = random.uniform(radius + 20, min(center_x, center_y) - 50)
    x = center_x + dist * math.cos(angle)
    y = center_y + dist * math.sin(angle)
    dx = random.uniform(-3, 3)
    dy = random.uniform(-3, 3)
    color = "#%06x" % random.randint(0, 0xFFFFFF)
    butterflies.append([x, y, dx, dy, color])

alarm_time = None
alarm_triggered = False

def set_alarm():
    global alarm_time, alarm_triggered
    alarm_time = alarm_entry.get()  
    alarm_triggered = False
    print("Alarm set for", alarm_time)
    alarm_button.config(bg="green", fg="white", text="Alarm Set")

def check_alarm():
    global alarm_triggered
    if alarm_time:
        t = time.localtime()
        current_time = f"{t.tm_hour:02d}:{t.tm_min:02d}"
        if current_time == alarm_time and not alarm_triggered:
            alarm_triggered = True
            trigger_alarm_effect()
    root.after(1000, check_alarm)

def trigger_alarm_effect():
    for b in butterflies:
        b[2] *= 3 
        b[3] *= 3
    
    try:
        winsound.Beep(1000, 500)  
    except:
        print("Beep failed")
    print("ALARM!")

alarm_entry = tk.Entry(root, font=("Arial", 18), bg="black", fg="white", insertbackground="white")
alarm_entry.place(x=50, y=50, width=150, height=35)

alarm_button = tk.Button(root, text="Set Alarm", command=set_alarm, font=("Arial", 16, "bold"),
                         bg="orange", fg="white", activebackground="green", activeforeground="white")
alarm_button.place(x=220, y=50, width=120, height=35)

check_alarm()

def draw_clock():
    canvas.delete("all")
    canvas.create_oval(center_x - radius, center_y - radius,
                       center_x + radius, center_y + radius, width=4, outline="white")

    for i in range(1, 13):
        angle = math.radians(i * 30 - 90)
        x = center_x + (radius - 40) * math.cos(angle)
        y = center_y + (radius - 40) * math.sin(angle)
        color = number_colors[i-1]
        canvas.create_text(x, y, text=str(i), font=("Arial", int(radius/10), "bold"), fill=color)

    t = time.localtime()
    hour = t.tm_hour % 12
    minute = t.tm_min
    second = t.tm_sec

    hour_angle = math.radians((hour + minute/60) * 30 - 90)
    hour_x = center_x + (radius - 120) * math.cos(hour_angle)
    hour_y = center_y + (radius - 120) * math.sin(hour_angle)
    canvas.create_line(center_x, center_y, hour_x, hour_y, width=8, fill="white")

    minute_angle = math.radians((minute + second/60) * 6 - 90)
    minute_x = center_x + (radius - 80) * math.cos(minute_angle)
    minute_y = center_y + (radius - 80) * math.sin(minute_angle)
    canvas.create_line(center_x, center_y, minute_x, minute_y, width=6, fill="cyan")

    second_angle = math.radians(second * 6 - 90)
    second_x = center_x + (radius - 60) * math.cos(second_angle)
    second_y = center_y + (radius - 60) * math.sin(second_angle)
    canvas.create_line(center_x, center_y, second_x, second_y, width=3, fill="red")
    canvas.create_oval(center_x-8, center_y-8, center_x+8, center_y+8, fill="white")

    for b in butterflies:
        x, y, dx, dy, color = b
        x += dx
        y += dy
        dist_center = math.sqrt((x - center_x)**2 + (y - center_y)**2)
        if dist_center < radius + 10 or x < 0 or x > screen_width or y < 0 or y > screen_height:
            dx, dy = -dx, -dy
            x += dx
            y += dy
        b[0], b[1], b[2], b[3] = x, y, dx, dy
        canvas.create_oval(x-5, y-5, x+5, y+5, fill=color, outline="")

    root.after(50, draw_clock)

draw_clock()
root.mainloop()
