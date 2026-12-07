import tkinter as tk
from generator import genereaza
window = tk.Tk()

window.title("Maze Solver")
window.geometry("800x600")

greeting=tk.Label(text="Alege dificultatea")
greeting.pack() 

buton=tk.Button(text="Genereaza labirint")
buton.pack()

canvas=tk.Canvas(window, width=400, height=400, bg="white")
canvas.pack()

def deseneaza(mat, start, stop):
    n=len(mat)
    m=len(mat[0])
    dim=20
    canvas.delete("all")
    for rand in range (n):
        for col in range (m):
            x1=col * dim
            y1= rand * dim
            x2=x1+dim
            y2=y1+dim
            if mat[rand][col]==1:
                canvas.create_rectangle(x1,y1,x2,y2, fill="black")
            else:
                canvas.create_rectangle(x1,y1,x2,y2,fill="white",outline="white")

    rand,col=start
    x1=col*dim
    y1=rand*dim
    x2=x1+dim
    y2=y1+dim
    canvas.create_rectangle(x1,y1,x2,y2, fill="green")
    rand,col=stop
    x1=col*dim
    y1=rand*dim
    x2=x1+dim
    y2=y1+dim
    canvas.create_rectangle(x1,y1,x2,y2, fill="red")


mat, start, stop = genereaza(11,11)
deseneaza(mat,start,stop)
       


tk.mainloop()


