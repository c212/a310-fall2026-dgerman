import math

map_str = """
.......
.......
.......
.......
.......
"""

map = [list(row) for row in map_str.split('\n') if row]
start = (0, 0)
goal = (len(map) - 1, len(map[0]) - 1)

movements = [(0, 1), (0, -1), (-1, 0), (1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]
#              N        S        W        E       SE      SW      NE       NW         

def distance(point1, point2):
    dx = point2[0] - point1[0]
    dy = point2[1] - point1[1]
    return math.sqrt(dx*dx + dy*dy)

def find_path(start, goal, map):
    distances = { (i, j): float('inf') for i in range(len(map)) for j in range(len(map[0]))}
    distances[start] = 0
    prev = {}
    pq = [(0, start)]

    while pq:
        dist, current = pq.pop(0)
        if current == goal:
            path = []
            while current in prev:
                path.append(current)
                current = prev[current]
            path.append(start)
            path.reverse()
            return distances[goal], path
        for dx, dy in movements:
            x, y = current[0] + dx, current[1] + dy
            if 0 <= x < len(map) and 0 <= y < len(map[0]):
                if map[x][y] != 'X':
                    new_dist = dist + 1 if dx == 0 or dy == 0 else distance(current, (x, y))
# please modify the line above so dist gets updated accordingly  ^ dist + distance(current, (x, y))
                    if new_dist < distances[(x, y)]:
                        distances[(x, y)] = new_dist
                        prev[(x, y)] = current
                        pq.append((new_dist, (x, y)))
                        pq.sort()

    return float('inf'), []

def mark_path(map, path):
    for i, (x, y) in enumerate(path):
        map[x][y] = chr(ord('a') + i)
    return map

shortest_length_path, shortest_path = find_path(start, goal,map)
map_with_path = mark_path(map, shortest_path)
print("Shortest path length:", shortest_length_path)
for row in map_with_path:
    print(''.join(row))
# here: ^ ' '.join(row) use space instead of the empty string for better scale 

