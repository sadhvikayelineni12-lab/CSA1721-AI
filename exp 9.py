import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 5), ('E', 2)],
    'C': [('F', 3)],
    'D': [('F', 1)],
    'E': [('F', 2)],
    'F': []
}

h = {'A': 6, 'B': 4, 'C': 3, 'D': 1, 'E': 2, 'F': 0}

def astar(start, goal):
    q = [(h[start], 0, start, [start])]
    while q:
        f, cost, node, path = heapq.heappop(q)
        if node == goal:
            print("Path:", path)
            print("Cost:", cost)
            return
        for n, w in graph[node]:
            heapq.heappush(q, (cost+w+h[n], cost+w, n, path+[n]))

astar('A', 'F')