def floyd_warshall(matrix):
    n = len(matrix)
    dist = [row[:] for row in matrix]
    
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    
    return dist


if __name__ == "__main__":
    INF = float('inf')
    graph_matrix = [
        [0, 3, INF],
        [INF, 0, 2],
        [INF, INF, 0]
    ]
    print(floyd_warshall(graph_matrix))  # [[0, 3, 5], [inf, 0, 2], [inf, inf, 0]]
