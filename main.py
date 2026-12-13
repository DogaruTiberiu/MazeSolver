import curses
import time
from bfs import bfs
from astar import astar
from solutie import reconstruieste
#transform ce este in fisierul.txt intr o matrice
with open("maze.txt",'r') as f:
    a = [linie.rstrip('\n') for linie in f if linie.rstrip('\n')]
caractere = {
        0: "·",
        1: "╵", 2: "╶", 4: "╷", 8: "╴",
        3: "└", 5: "│", 9: "┘", 6: "┌", 10: "─", 12: "┐",
        7: "├", 11: "┴", 13: "┤", 14: "┬",
        15: "┼",16: '1', 17: '#', 18: '+', 19: '-', 20:'|'
    }    
n,m=len(a),len(a[0])
mat=[[0]*m for i in range(n)]
#contruiesc matricea binara pentru cea din fisierul.txt
for i in range(n):
    for j in range(m):
        if a[i][j] in (' ','S','E','0'):#daca este Start/Stop sau e drum liber
            mat[i][j]=0
        elif a[i][j] in caractere.values():#daca este perete
            mat[i][j]=1                                
        else:
            mat[i][j]=int(a[i][j])#daca este pur si simplu un numar
        if  a[i][j]=='S':
            start=(i,j)
        if  a[i][j]=='E':
            stop=(i,j)
            
if n<100 and m<100:
    ok=bfs(start,stop,n,m,mat)
else:
    ok=astar(start,stop,n,m,mat)

if ok==-1:
    print("Nu exista solutie!")
else:
    #lista cu drumul parcurs
    drum=reconstruieste(stop,start,ok)
    stdscr = curses.initscr()
    curses.noecho()
    curses.curs_set(0)

    try:
        for i in range(n):
            for j in range(m):
                stdscr.addstr(i, j, a[i][j])
            stdscr.refresh()
        
        for i, j in reversed(drum):
            stdscr.addstr(i, j, "*")
            stdscr.refresh()
            time.sleep(0.25)

        stdscr.getch()
    finally:
        curses.endwin()