import base64
import cv2
import numpy
from astar import astar
from solutie import reconstruieste

prag=180   # pixelii mai inchisi de atat sunt zid 
pad=20     # bordura adaugata in jurul imaginii 


def citeste_imagine(nume):
    img = cv2.imread(nume)
    img = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    return img # citeste poza si o micsoreaza la jumatate


def fa_matrice(img):
    # alb-negru: 1 = zid (inchis la culoare), 0 = drum (deschis)
    gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, mat = cv2.threshold(gri, prag, 1, cv2.THRESH_BINARY_INV)

    #o bordura de drum liber in jur, ca sa pot "inconjura" labirintul
    mat = numpy.pad(mat, pad, constant_values=0)

    #tot ce e in afara labirintului devine zid
    copie = cv2.morphologyEx(mat, cv2.MORPH_CLOSE, numpy.ones((31, 31), numpy.uint8))
    cv2.floodFill(copie, None, (0, 0), 2)
    mat[copie == 2] = 1

    return mat


def cel_mai_apropiat_liber(mat, punct):
    # mut punctul pe cel mai apropiat pixel liber din labirintul propriu-zis
    # (cea mai mare zona libera; zonele mici sunt sageti, litere sau colturi izolate)
    nr, zone = cv2.connectedComponents((mat == 0).astype(numpy.uint8), connectivity=4)
    marimi = numpy.bincount(zone.ravel())
    marimi[0] = 0                       # zona 0 = zidurile, nu ne intereseaza
    labirint = numpy.argmax(marimi)
    zerouri = numpy.argwhere(zone == labirint)
    distante = numpy.sum((zerouri - punct) ** 2, axis=1)
    return tuple(zerouri[numpy.argmin(distante)].tolist())


def gaseste_drum(mat, start, stop):
    # start si stop vin in coordonatele imaginii micsorate, fara bordura
    start = cel_mai_apropiat_liber(mat, (start[0] + pad, start[1] + pad))
    stop = cel_mai_apropiat_liber(mat, (stop[0] + pad, stop[1] + pad))

    n, m = mat.shape
    viz = astar(start, stop, n, m, mat)
    if viz == -1:
        return None

    drum = reconstruieste(stop, start, viz)
    # scot bordura, ca drumul sa fie in coordonatele imaginii
    return [(rand - pad, col - pad) for rand, col in drum]


def pentru_ecran(img, latime_max, inaltime_max):
    # micsorez poza ca sa incapa pe canvas si o transform in text pentru tkinter
    inaltime, latime = img.shape[:2]
    scara = min(latime_max / latime, inaltime_max / inaltime)
    mica = cv2.resize(img, None, fx=scara, fy=scara, interpolation=cv2.INTER_AREA)
    date = base64.b64encode(cv2.imencode(".png", mica)[1].tobytes()).decode()
    return date, scara, mica.shape[1], mica.shape[0]