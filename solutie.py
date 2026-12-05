#refacere drum
def reconstruieste(stop,start,viz):
    drum=[stop]
    v=[-1,0,1,0]
    v1=[0,1,0,-1]
    k,l=stop

    while (k,l)!=start:
        for i in range(4):
            nr=k+v[i]
            col=l+v1[i]

            if (nr,col) in viz and viz[(nr,col)] == viz[(k,l)]-1 :
                drum.append((nr,col))
                k,l=nr,col
                break

    return drum
