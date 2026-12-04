with open("maze.txt",'r') as f:
    a = [linie.rstrip('\n') for linie in f if linie.rstrip('\n')]
       
n,m=len(a),len(a[0])
mat=[[0]*m for i in range(n)]
for i in range(n):
    for j in range(m):
        if a[i][j] in (' ','S','E','0'):
            mat[i][j]=0
        elif a[i][j] in ('1','#','+','-','|'):
            mat[i][j]=1                                
        else:
            mat[i][j]=int(a[i][j])
        if  a[i][j]=='S':
            start=[i,j]
        if  a[i][j]=='E':
            stop=[i,j]
print(start)
print(stop)

  
