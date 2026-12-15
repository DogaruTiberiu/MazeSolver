import tkinter as tk
from tkinter import filedialog
from generator import genereaza , dimensiuni
from bfs import bfs
from astar import astar
from solutie import reconstruieste

LATIME_MAX = 700
INALTIME_MAX = 480 #spatiu maxim (pixeli) ptr labirint

# labirintul afisat acum (il tin minte ca sa-l poata folosi butonul Rezolva)
stare = {"mat": None, "start": None, "stop": None, "dim": 15}


window = tk.Tk()
window.title("Maze Solver")
window.geometry("800x600")

greeting=tk.Label(text="Alege dificultatea")
greeting.pack() 


canvas=tk.Canvas(window, width=400, height=400, bg="white")
canvas.pack()

def coloreaza(rand, col, culoare):
    dim = stare["dim"]
    x1= col * dim
    y1= rand * dim
    x2 = x1 + dim
    y2 = y1 + dim
    canvas.create_rectangle(x1, y1, x2 , y2, fill=culoare, outline = culoare)

def deseneaza(mat, start, stop):
    n=len(mat)
    m=len(mat[0])

    
    stare["dim"] = max(1, min(LATIME_MAX // m, INALTIME_MAX // n))

    # tin minte labirintul, pentru butonul Rezolva
    stare["mat"] = mat
    stare["start"] = start
    stare["stop"] = stop

    #canvasul are exact marimea labirintului
    canvas.config(width=m * stare["dim"], height=n * stare["dim"])

    canvas.delete("all")
    for rand in range (n):
        for col in range (m):
            if mat[rand][col]==1:
                culoare = "black"
            else:
                culoare = "white"
            coloreaza(rand, col, culoare)
    coloreaza(start[0], start[1], "green")
    coloreaza(stop[0], stop[1], "red")
def genereaza_si_deseneaza(nivel):
     n , m = dimensiuni(nivel)
     mat , start , stop = genereaza( n , m)
     deseneaza ( mat , start , stop)


bara = tk.Frame(window)
bara.pack(before=canvas)
tk.Button(bara, text="Usor", command=lambda: genereaza_si_deseneaza("usor")).pack(side="left")
tk.Button(bara, text="Mediu", command=lambda: genereaza_si_deseneaza("mediu")).pack(side="left")
tk.Button(bara, text="Greu", command=lambda: genereaza_si_deseneaza("greu")).pack(side="left")






       


tk.mainloop()


#de legat

