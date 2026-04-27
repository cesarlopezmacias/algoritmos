import time
import random
from collections import deque

# -------------------------
# MAPAS
# -------------------------

# Mapa estático 1
grid1 = [
 [0,0,0,1,0],
 [1,1,0,1,0],
 [0,0,0,0,0],
 [0,1,1,1,0],
 [0,0,0,0,0]
]

# Mapa estático 2
grid2 = [
 [0,1,0,0,0],
 [0,1,0,1,0],
 [0,0,0,1,0],
 [1,1,0,0,0],
 [0,0,0,1,0]
]

# Generar mapa dinámico
def generar_mapa(n, m):
    return [[random.choice([0,0,0,1]) for _ in range(m)] for _ in range(n)]

grid3 = generar_mapa(5,5)

# -------------------------
# BFS
# -------------------------
def bfs(grid, start, goal):
    queue = deque([start])
    visited = set()

    while queue:
        node = queue.popleft()
        if node == goal:
            return True

        if node in visited:
            continue

        visited.add(node)
        x, y = node

        moves = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        for nx, ny in moves:
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
                if grid[nx][ny] == 0:
                    queue.append((nx, ny))
    return False

# -------------------------
# DFS
# -------------------------
def dfs(grid, start, goal):
    stack = [start]
    visited = set()

    while stack:
        node = stack.pop()
        if node == goal:
            return True

        if node in visited:
            continue

        visited.add(node)
        x, y = node

        moves = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        for nx, ny in moves:
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
                if grid[nx][ny] == 0:
                    stack.append((nx, ny))
    return False

# -------------------------
# A*
# -------------------------
import heapq

def heuristica(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start))
    visited = set()

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            return True

        if current in visited:
            continue

        visited.add(current)
        x, y = current

        moves = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        for nx, ny in moves:
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
                if grid[nx][ny] == 0:
                    prioridad = heuristica((nx,ny), goal)
                    heapq.heappush(open_list, (prioridad, (nx, ny)))
    return False

# -------------------------
# BATERÍA DE PRUEBAS
# -------------------------

def probar_algoritmo(nombre, funcion, grid):
    inicio = time.time()
    funcion(grid, (0,0), (4,4))
    fin = time.time()
    print(f"{nombre} -> Tiempo: {fin - inicio:.6f} segundos")

print("=== MAPA ESTÁTICO 1 ===")
probar_algoritmo("BFS", bfs, grid1)
probar_algoritmo("DFS", dfs, grid1)
probar_algoritmo("A*", astar, grid1)

print("\n=== MAPA ESTÁTICO 2 ===")
probar_algoritmo("BFS", bfs, grid2)
probar_algoritmo("DFS", dfs, grid2)
probar_algoritmo("A*", astar, grid2)

print("\n=== MAPA DINÁMICO ===")
probar_algoritmo("BFS", bfs, grid3)
probar_algoritmo("DFS", dfs, grid3)
probar_algoritmo("A*", astar, grid3)
