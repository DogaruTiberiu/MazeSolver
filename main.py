from bfs import bfs
from astar import astar
from solutie import reconstruieste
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
for i in range(n):
    for j in range(m):
        if a[i][j] in (' ','S','E','0'):
            mat[i][j]=0
        elif a[i][j] in caractere.values():
            mat[i][j]=1                                
        else:
            mat[i][j]=int(a[i][j])
        if  a[i][j]=='S':
            start=(i,j)
        if  a[i][j]=='E':
            stop=(i,j)
            
if n<150 and m<150:
    ok=bfs(start,stop,n,m,mat)
else:
    ok=astar(start,stop,n,m,mat)
# faci cu curses ca sa apara treptat drumul(rezolvarea),si sa schimbi in A*
if ok==-1:
    print("Nu exista solutie!")
else:
    drum=reconstruieste(stop,start,ok)
    for i in range(n):
        for j in range(m):
            if (i,j) in drum:
                print("*",end="")
            else:
                print(a[i][j],end="")
        print()
