# import heapq

# def dijkstra(graph, source):
#     # Initialize distances and previous vertex tracker
#     Dist = {v: float('inf') for v in graph}
#     Prev = {v: None for v in graph}
#     Dist[source] = 0

#     # Priority queue: (distance, vertex)
#     pq = [(0, source)]

#     while pq:
#         curr_dist, v = heapq.heappop(pq)

#         # Skip if this distance is not up to date
#         if curr_dist > Dist[v]:
#             continue

#         # Explore each neighbor
#         for neighbor, length in graph[v]:
#             distance = curr_dist + length
#             if distance < Dist[neighbor]:
#                 Dist[neighbor] = distance
#                 Prev[neighbor] = v
#                 heapq.heappush(pq, (distance, neighbor))

#     return Dist, Prev


# # Example graph (adjacency list)
# graph = {
#     'A': [('B', 4), ('C', 2)],
#     'B': [('A', 4), ('C', 3), ('D', 2), ('E', 3)],
#     'C': [('A', 2), ('B', 3), ('D', 4)],
#     'D': [('B', 2), ('C', 4), ('E', 1)],
#     'E': [('B', 3), ('D', 1)]
# }

# # Run Dijkstra from source 'A'
# source = 'A'
# Dist, Prev = dijkstra(graph, source)

# # Print results
# print("Vertex\tDistance from", source, "\tPrevious Vertex")
# for v in graph:
#     print(v, "\t", Dist[v], "\t\t", Prev[v])

class Graph:
    def __init__(self, size):
        self.adj_matrix = [[0] * size for _ in range(size)]
        self.size = size
        self.vertex_data = [''] * size

    def add_edge(self, u, v, weight):
        if 0 <= u < self.size and 0 <= v < self.size:
            self.adj_matrix[u][v] = weight
            self.adj_matrix[v][u] = weight  # For undirected graph

    def add_vertex_data(self, vertex, data):
        if 0 <= vertex < self.size:
            self.vertex_data[vertex] = data

    def dijkstra(self, start_vertex_data):
        start_vertex = self.vertex_data.index(start_vertex_data)
        distances = [float('inf')] * self.size
        distances[start_vertex] = 0
        visited = [False] * self.size

        for _ in range(self.size):
            min_distance = float('inf')
            u = None
            for i in range(self.size):
                if not visited[i] and distances[i] < min_distance:
                    min_distance = distances[i]
                    u = i

            if u is None:
                break

            visited[u] = True

            for v in range(self.size):
                if self.adj_matrix[u][v] != 0 and not visited[v]:
                    alt = distances[u] + self.adj_matrix[u][v]
                    if alt < distances[v]:
                        distances[v] = alt

        return distances

g = Graph(7)

g.add_vertex_data(0, 'A')
g.add_vertex_data(1, 'B')
g.add_vertex_data(2, 'C')
g.add_vertex_data(3, 'D')
g.add_vertex_data(4, 'E')
g.add_vertex_data(5, 'F')
g.add_vertex_data(6, 'G')

g.add_edge(3, 0, 4)  # D - A, weight 5
g.add_edge(3, 4, 2)  # D - E, weight 2
g.add_edge(0, 2, 3)  # A - C, weight 3
g.add_edge(0, 4, 4)  # A - E, weight 4
g.add_edge(4, 2, 4)  # E - C, weight 4
g.add_edge(4, 6, 5)  # E - G, weight 5
g.add_edge(2, 5, 5)  # C - F, weight 5
g.add_edge(2, 1, 2)  # C - B, weight 2
g.add_edge(1, 5, 2)  # B - F, weight 2
g.add_edge(6, 5, 5)  # G - F, weight 5

# Dijkstra's algorithm from D to all vertices
print("\nDijkstra's Algorithm starting from vertex D:")
distances = g.dijkstra('D')
for i, d in enumerate(distances):
    print(f"Distance from D to {g.vertex_data[i]}: {d}")