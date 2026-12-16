import tkinter as tk
from tkinter import filedialog
import subprocess
import sys
import os
from generator import genereaza , dimensiuni, salveaza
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

mesaj = tk.Label(window , text = "")
mesaj.pack()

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

def incarca_fisier():
    nume = filedialog.askopenfilename(title="Alege un labirint",
                                      filetypes=[("Fisiere text", "*.txt")])
    if not nume:
        return      #a renuntat :(

    with open(nume, "r", encoding="utf-8") as f:
        a = [linie.rstrip("\n") for linie in f if linie.rstrip("\n")]

    n = len(a)
    m = len(a[0])
    mat = [[0] * m for i in range(n)]
    start = None
    stop = None

    for i in range(n):
        for j in range(m):
            #  S,E,0 = drum liber, restul = zid
            if a[i][j] in " SE0":
                mat[i][j] = 0
            else:
                mat[i][j] = 1
            if a[i][j] == "S":
                start = (i, j)
            if a[i][j] == "E":
                stop = (i, j)

    if start is None or stop is None:
        mesaj.config(text="Fisierul nu are S si E")
        return

    deseneaza(mat, start, stop)
    mesaj.config(text="Labirint incarcat din fisier")

def salveaza_fisier():
    if stare["mat"] is None:
        mesaj.config(text="genereaza mai intai un labirint")
        return

    nume = filedialog.asksaveasfilename(title="Salveaza labirintul",
                                        defaultextension=".txt",
                                        filetypes=[("Fisiere text", "*.txt")])
    if not nume:
        return      # cancel :(

    salveaza(stare["mat"], stare["start"], stare["stop"], nume)
    mesaj.config(text="Labirint salvat")

def animeaza( drum, i , mat):
    if stare["mat"] is not mat:
        return   #s a generat alt labirint intre timp
    if i>= len(drum):
        return  #deja am colorat drumul

    rand , col = drum[i]
    if(rand, col) !=stare["start"] and (rand, col) != stare["stop"]:
        coloreaza(rand , col , "orange")

    canvas.after(20 , animeaza, drum , i+1, mat)


def rezolva():
    if stare["mat"] is None:
        mesaj.config(text = "Mai intai genereaza un labirint.")
        return

    mat = stare["mat"]
    start = stare["start"]
    stop = stare["stop"]
    n = len(mat)
    m = len(mat[0])

    if start == stop:
        mesaj.config(text = "0 pasi")
        return

    if n <100 and m < 100:  #bfs pe lab mici, a* pe cele mari
        viz = bfs(start, stop ,  n , m ,mat)
    else:
        viz = astar(start,stop, n , m ,mat)

    if viz == -1:
        mesaj.config(text = "Nicio solutie!")
        return

    drum = reconstruieste(stop, start, viz)
    drum.reverse()
    mesaj.config(text = "Drum gasit:" + str(viz[stop]) + "pasi")
    animeaza(drum , 0 , mat)

def deschide_labirintimg():
    nume = filedialog.askopenfilename(title="Alege o imagine",
                                      filetypes=[("Imagini", "*.png")])
    if not nume:
        return      #cancel :(

    folder = os.path.dirname(os.path.abspath(__file__))
    subprocess.Popen([sys.executable, "labirintimg.py", nume], cwd=folder)
    mesaj.config(text="Click pe start, apoi pe final, apoi apasa ESC")

bara = tk.Frame(window)
bara.pack(before=canvas)
tk.Button(bara, text="Usor", command=lambda: genereaza_si_deseneaza("usor")).pack(side="left")
tk.Button(bara, text="Mediu", command=lambda: genereaza_si_deseneaza("mediu")).pack(side="left")
tk.Button(bara, text="Greu", command=lambda: genereaza_si_deseneaza("greu")).pack(side="left")
tk.Button(bara, text = "Rezolva", command=rezolva).pack(side = "left", padx=10)
tk.Button(bara, text="Incarca fisier", command=incarca_fisier).pack(side="left")
tk.Button(bara, text="Salveaza", command=salveaza_fisier).pack(side="left")
tk.Button(bara, text="Labirint din imagine", command=deschide_labirintimg).pack(side="left")

tk.mainloop()