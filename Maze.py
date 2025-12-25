import tkinter as tk
from tkinter import messagebox

class Element:
    def __init__(self, row, col, dir):
        self.row = row
        self.col = col
        self.dir = dir

def find_path(matrix, start, end):
    rows = len(matrix)
    cols = len(matrix[0])
    stack = [Element(start[0], start[1], 0)]
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    visited = set()
    visited.add(start)
    path = [start]

    while stack:
        current = stack.pop()
        if (current.row, current.col) == end:
            return path  

        while current.dir < len(directions):
            direction = directions[current.dir]
            new_row = current.row + direction[0]
            new_col = current.col + direction[1]
            next_pos = (new_row, new_col)
            current.dir += 1

            if (0 <= new_row < rows and 0 <= new_col < cols and 
                matrix[new_row][new_col] == 1 and next_pos not in visited):
                
                stack.append(current)
                stack.append(Element(new_row, new_col, 0))
                visited.add(next_pos)
                path.append(next_pos)
                break
        else:
            path.pop()

    return None

def draw_path_tk(matrix, path, start, end):
    rows, cols = len(matrix), len(matrix[0])
    cell_size = 40
    user_pos = [start[0], start[1]]
    path_index = 1

    window = tk.Tk()
    window.title("MAZE_RUNNER")

    canvas = tk.Canvas(window, width=cols * cell_size, height=rows * cell_size)
    canvas.pack()

  
    def draw_matrix():
        for i in range(rows):
            for j in range(cols):
                x1, y1 = j * cell_size, i * cell_size
                x2, y2 = x1 + cell_size, y1 + cell_size
                color = "white" if matrix[i][j] == 1 else "gray"
                canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")

 
    def draw_position():
        canvas.create_rectangle(start[1] * cell_size, start[0] * cell_size,
                                (start[1] + 1) * cell_size, (start[0] + 1) * cell_size,
                                fill="green", outline="black")
        canvas.create_rectangle(end[1] * cell_size, end[0] * cell_size,
                                (end[1] + 1) * cell_size, (end[0] + 1) * cell_size,
                                fill="blue", outline="black")
        
       
        for pos in path[:path_index]:
            x1, y1 = pos[1] * cell_size, pos[0] * cell_size
            x2, y2 = x1 + cell_size, y1 + cell_size
            canvas.create_rectangle(x1, y1, x2, y2, fill="red", outline="black")

        # رسم موقعیت فعلی کاربر
        canvas.create_rectangle(user_pos[1] * cell_size, user_pos[0] * cell_size,
                                (user_pos[1] + 1) * cell_size, (user_pos[0] + 1) * cell_size,
                                fill="yellow", outline="black")

    draw_matrix()
    draw_position()

    def move(event):
        nonlocal path_index
        direction_map = {'Up': (-1, 0), 'Down': (1, 0), 'Left': (0, -1), 'Right': (0, 1)}
        if event.keysym in direction_map:
            new_row = user_pos[0] + direction_map[event.keysym][0]
            new_col = user_pos[1] + direction_map[event.keysym][1]
            if (new_row, new_col) == path[path_index]:
                user_pos[0], user_pos[1] = new_row, new_col
                path_index += 1
                canvas.delete("all")
                draw_matrix()
                draw_position()
                if (new_row, new_col) == end:
                    messagebox.showinfo("Congratulations!", "You're on the right track!")
            else:
                messagebox.showerror("Error", "The path is wrong. Try again.")

    window.bind("<Key>", move)
    window.mainloop()

matrix = [
    [1, 0, 1, 1, 1],
    [1, 1, 0, 0, 1],
    [0, 1, 1, 0, 1],
    [1, 0, 1, 1, 1],
    [1, 1, 1, 0, 1]
]
start = (0, 0)
end = (4, 4)

path = find_path(matrix, start, end)
if path:
    draw_path_tk(matrix, path, start, end)
else:
    print("The route does not exist!")
