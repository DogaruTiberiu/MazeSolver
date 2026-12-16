import cv2
import numpy 
import sys
from astar import astar
from solutie import reconstruieste
img = cv2.imread(sys.argv[1] if len(sys.argv)>1 else "poza-1.png")
img=cv2.resize(img,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
img_cop=img.copy()
#pun START si STOP prin input-ul userului
start=None
stop=None
def click(event, x, y, flags, param):
    global start, stop

    if event == cv2.EVENT_LBUTTONDOWN:

        if start is None:
            start = (y, x)
            cv2.drawMarker(
                img_cop, (x, y), (0, 255, 0),
                markerType=cv2.MARKER_CROSS,
                markerSize=25,
                thickness=2
            )
            

        elif stop is None:
            stop = (y, x)
            cv2.drawMarker(
                img_cop, (x, y), (0, 0, 255),
                markerType=cv2.MARKER_CROSS,
                markerSize=25,
                thickness=2
            )
            

cv2.namedWindow("Labirint")
cv2.setMouseCallback("Labirint", click)

while True:
    cv2.imshow("Labirint", img_cop)
    
    if cv2.waitKey(1)==27 and start is not None and stop is not None :
        break

cv2.destroyAllWindows()

#transform imaginea doar in tonuri de alb,negru,gri si fac matricea binara
img_gri=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_,mat_bin = cv2.threshold(img_gri, 180, 1, cv2.THRESH_BINARY_INV)

#adaug o bordura uniforma de 20 px
pad = 20
mat_bin = numpy.pad(mat_bin, pad, constant_values=0)
start = (start[0] + pad, start[1] + pad)
stop = (stop[0] + pad, stop[1] + pad)

#blochez exteriorul labirintului cu 1
copie = cv2.morphologyEx(mat_bin, cv2.MORPH_CLOSE, numpy.ones((31, 31), numpy.uint8))
cv2.floodFill(copie, None, (0, 0), 2)
mat_bin[copie == 2] = 1

#mut start și stop pe cel mai apropiat 0 din coridor
zerouri = numpy.argwhere(mat_bin == 0)
start = tuple(zerouri[numpy.argmin(numpy.sum((zerouri - start) ** 2, axis=1))].tolist())
stop = tuple(zerouri[numpy.argmin(numpy.sum((zerouri - stop) ** 2, axis=1))].tolist())

n, m = len(mat_bin),len(mat_bin[0])
ok = astar(start, stop, n, m, mat_bin)
if ok == -1:
    print("Nu exista solutie!")
else:
    drum=reconstruieste(stop,start,ok)
    drum = numpy.array([[c - pad, r - pad] for r, c in drum], dtype=numpy.int32)
    cv2.polylines(img, [drum], isClosed=False, color=(255, 0, 0), thickness=2)
    cv2.imshow("Labirint rezolvat", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()