#BFS
from collections import deque
def bfs(start,stop,n,m,mat):
    viz={}
    viz[start]=0
    coada=deque([(start[0],start[1],0)])
    v=[-1,0,1,0]
    v1=[0,1,0,-1]
    while coada:
        k,l,d=coada.popleft()

        for i in range(4):
            viz[(k,l)]=d
            nr=k+v[i]
            col=l+v1[i]

            if 0<=nr and nr<n and 0<=col and col<m:
                if mat[nr][col]==0 and (nr,col) not in viz:
                    viz[(nr,col)]=d+1
                    if (nr,col)==stop:
                        return viz     
                    coada.append((nr,col,d+1))
    return -1
