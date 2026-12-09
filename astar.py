import heapq
#algoritm astar
def astar(start, stop, n, m, mat):
    if start == stop:
        return {start: 0}

    viz = {start: 0}

    # Distanța Manhattan
    def h(r, c):
        return abs(r - stop[0]) + abs(c - stop[1])

    # Coada stochează: (f_score, distanta_d, rand, coloana)
    coada = [(h(start[0], start[1]), 0, start[0], start[1])]

    v = [-1, 0, 1, 0]
    v1 = [0, 1, 0, -1]

    while coada:
        _, d, k, l = heapq.heappop(coada)

        for i in range(4):
            nr = k + v[i]
            col = l + v1[i]

            if 0 <= nr < n and 0 <= col < m:
                if mat[nr][col] == 0 and (nr, col) not in viz:
                    viz[(nr, col)] = d + 1
                    if (nr, col) == stop:
                        return viz
                    f = (d + 1) + h(nr, col)
                    heapq.heappush(coada, (f, d + 1, nr, col))

    return -1