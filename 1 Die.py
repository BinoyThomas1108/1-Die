import tkinter as tk
import random

# Dice pip positions (center points)
positions = { 1: [(100, 100)],
              2: [(60, 60), (140, 140)],
              3: [(60, 60), (100, 100), (140, 140)],
              4: [(60, 60), (60, 140), (140, 60), (140, 140)],
              5: [(60, 60), (60, 140), (100, 100), (140, 60), (140, 140)],
              6: [(60, 60), (60, 100), (60, 140), (140, 60), (140, 100), (140, 140)]
            }

# Draw a dice face
def draw_face(number):
  canvas.delete("all")  
  canvas.create_rectangle(20, 20, 180, 180, outline="black", width=3, fill="white")
  for (x, y) in positions[number]:
    canvas.create_oval(x-10, y-10, x+10, y+10, fill="black")

# Animation step
def animate():
  global frames_done
  n = random.randint(1, 6)
  draw_face(n)
  frames_done += 1

  if frames_done < 12:   # ~1 second of rolling
    root.after(80, animate)
  else:
    final = random.randint(1, 6)
    draw_face(final)
    result_label.config(text=f"You rolled: {final}")
    roll_button.config(state="normal")

# Roll button pressed
def roll_dice():
  global frames_done
  frames_done = 0
  result_label.config(text="")
  roll_button.config(state="disabled")
  animate()

root = tk.Tk()
root.title("Dice Roll Animation")

canvas = tk.Canvas(root, width=200, height=200, bg="white")
canvas.pack(pady=15)

roll_button = tk.Button(root, text="Roll Dice", font=("Arial", 16, "bold"), command=roll_dice)
roll_button.pack()

result_label = tk.Label(root, text="", font=("Arial", 18, "bold"))
result_label.pack(pady=10)

root.mainloop()
