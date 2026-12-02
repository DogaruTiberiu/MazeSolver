with open("maze.txt") as f:
    a = [linie.split() for linie in f]
n,m=len(a),len(a[0])
mat=[[0]*m for i in range(n)]
start=[]
stop=[]
for i in range(n):
    for j in range(m):
        mat[i][j]=int(a[i][j])
        if mat[i][j]==2:
            start=[i,j]
        elif mat[i][j]==3:
            stop=[i,j]
print(start)
print(stop)

