import turtle
import tkinter as tk
from tkinter import messagebox

def draw_edge(length, depth):
    if depth == 0:
        turtle.forward(length)
    else:
        length /= 3
        draw_edge(length, depth - 1)
        turtle.right(60)   # inward instead of outward
        draw_edge(length, depth - 1)
        turtle.left(120)   # opposite direction
        draw_edge(length, depth - 1)
        turtle.right(60)
        draw_edge(length, depth - 1)

def draw_pattern(sides, length, depth):
    turtle.speed(0)
    turtle.penup()
    turtle.goto(-length / 2, length / 2)
    turtle.pendown()
    angle = 360 / sides
    for _ in range(sides):
        draw_edge(length, depth)
        turtle.right(angle)
    turtle.done()

def start_drawing():
    try:
        sides = int(entry_sides.get())
        length = float(entry_length.get())
        depth = int(entry_depth.get())
        
        if sides < 3 or length <= 0 or depth < 0:
            messagebox.showerror("Invalid Input", "Enter valid values: sides ≥ 3, length > 0, depth ≥ 0.")
            return
        
        root.destroy()
        turtle.reset()
        draw_pattern(sides, length, depth)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter numeric values.")

# Tkinter GUI
root = tk.Tk()
root.title("Fractal Pattern Generator")

tk.Label(root, text="Number of sides:").grid(row=0, column=0, padx=10, pady=5)
entry_sides = tk.Entry(root)
entry_sides.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Side length:").grid(row=1, column=0, padx=10, pady=5)
entry_length = tk.Entry(root)
entry_length.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Recursion depth:").grid(row=2, column=0, padx=10, pady=5)
entry_depth = tk.Entry(root)
entry_depth.grid(row=2, column=1, padx=10, pady=5)

tk.Button(root, text="Draw Pattern", command=start_drawing).grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()
