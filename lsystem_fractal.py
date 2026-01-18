import tkinter as tk
import turtle


# STEP 3 — L-System Engine
def expand_lsystem(axiom, rules, iterations):
    current = axiom
    for _ in range(iterations):
        next_string = ""
        for char in current:
            if char in rules:
                next_string += rules[char]
            else:
                next_string += char
        current = next_string
    return current


# STEP 4 — Turtle Command Parser  ✅ (place here)
def draw_lsystem(turtle_obj, instructions, angle, length=5):
    turtle_obj.clear()
    turtle_obj.penup()
    turtle_obj.goto(0, -250)
    turtle_obj.setheading(90)
    turtle_obj.pendown()

    for cmd in instructions:
        if cmd == "F":
            turtle_obj.forward(length)
        elif cmd == "+":
            turtle_obj.right(angle)
        elif cmd == "-":
            turtle_obj.left(angle)


# STEP 6 — Generate Button Logic
def generate_fractal():
    axiom = axiom_entry.get()
    rules_input = rules_entry.get()
    angle = float(angle_entry.get())
    iterations = int(iter_entry.get())

    rules = {}
    rule_list = rules_input.split(",")

    for rule in rule_list:
        key, value = rule.split(":")
        rules[key.strip()] = value.strip()

    result = expand_lsystem(axiom, rules, iterations)
    draw_lsystem(t, result, angle)


# STEP 2 — GUI Setup
root = tk.Tk()
root.title("L-System Fractal Architect")
root.geometry("1000x600")
control_frame = tk.Frame(root, padx=10, pady=10)
control_frame.pack(side=tk.LEFT, fill=tk.Y)

tk.Label(control_frame, text="Axiom").pack()
axiom_entry = tk.Entry(control_frame)
axiom_entry.insert(0, "F")
axiom_entry.pack()

tk.Label(control_frame, text="Rules (F:F+F-F)").pack()
rules_entry = tk.Entry(control_frame)
rules_entry.insert(0, "F:F+F-F")
rules_entry.pack()

tk.Label(control_frame, text="Angle").pack()
angle_entry = tk.Entry(control_frame)
angle_entry.insert(0, "90")
angle_entry.pack()

tk.Label(control_frame, text="Iterations").pack()
iter_entry = tk.Entry(control_frame)
iter_entry.insert(0, "4")
iter_entry.pack()

generate_btn = tk.Button(control_frame, text="Generate", command=generate_fractal)
generate_btn.pack(pady=20)
canvas = tk.Canvas(root, width=800, height=600)
canvas.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

screen = turtle.TurtleScreen(canvas)
t = turtle.RawTurtle(screen)
t.speed(0)
t.hideturtle()


# (rest of GUI code here...)

root.mainloop()
