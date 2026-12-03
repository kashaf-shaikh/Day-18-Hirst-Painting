# Day 18 – Hirst Painting

## Overview

This project creates a colorful dot painting using Python's Turtle graphics module.

The program draws 100 colored dots arranged in a 10 × 10 grid. Each dot gets a random color selected from a predefined RGB color palette.

The project is inspired by the dot paintings of artist Damien Hirst.

## Features

- Creates a 10 × 10 grid of colored dots.
- Uses randomly selected colors from an RGB color palette.
- Draws dots with consistent spacing and size.
- Uses Python Turtle to create graphics.
- Keeps the turtle cursor hidden while drawing.

## Project Structure

```text
Day-18-Hirst-Painting/
│
└── main.py
```

## How the Project Works

### 1. RGB Color Mode

```python
turtle.colormode(255)
```

Sets Turtle's color mode to RGB values ranging from 0 to 255.

This allows the program to use custom RGB colors instead of standard color names.

### 2. Color Palette

```python
color_list = [
    (229, 228, 227),
    (226, 224, 225),
    (198, 175, 119)
]
```

Stores RGB color combinations in a list.

The program randomly selects colors from this list for the dots.

### 3. Turtle Setup

```python
timmy = Turtle()
timmy.penup()
timmy.hideturtle()
timmy.speed(0)
```

- Creates a Turtle object.
- `penup()` prevents unwanted lines.
- `hideturtle()` hides the turtle cursor.
- `speed(0)` sets the fastest drawing speed.

### 4. Starting Position

```python
timmy.setheading(225)
timmy.forward(300)
timmy.setheading(0)
```

Moves the turtle to the starting position before drawing the painting.

### 5. Drawing the Dot Grid

The `draw_hist_line()` function uses a loop to draw 100 dots.

- `random.choice(color_list)` selects a random color.
- `timmy.dot(20)` draws a dot with a size of 20.
- `timmy.forward(50)` moves the turtle to the next dot.
- `dot_count % 10 == 0` checks when a row is complete.
- The turtle changes direction and moves to the next row.

This creates 10 rows with 10 dots in each row.

### 6. Screen Setup

```python
screen = Screen()
screen.exitonclick()
```

Keeps the painting window open until the user clicks on it.

## Python Concepts Used

- Turtle Graphics
- Random Module
- RGB Color Mode
- Lists and Tuples
- Functions
- For Loops
- Conditional Statements
- Modulo Operator (`%`)
- Random Selection (`random.choice()`)
- Object-Oriented Programming (Turtle object)

## Python Libraries Used

| Library | Purpose |
|---|---|
| `turtle` | Creates the dot painting using graphics. |
| `random` | Selects random colors from the color palette. |
| `colorgram` | Can extract RGB colors from an image. |

**Note:** The `colorgram` extraction code is currently commented out. The project uses the predefined RGB color list instead.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-18-Hirst-Painting
```

3. Run the Python file:

```bash
python main.py
```

4. A Turtle graphics window will open and display the painting.

## What I Learned

Through this project, I learned how to create graphics using Python Turtle, work with RGB colors, randomly select items from a list, and control the turtle's movement using loops and conditions.

I also learned how the modulo operator can help identify when a row of dots is complete.

---

**Day 18 of 100 Days of Code – Python Bootcamp**