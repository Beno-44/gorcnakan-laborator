from collections import deque


def topological_sort(graph):
    indegree = {u: 0 for u in graph}
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1
            
    queue = deque([u for u in graph if indegree[u] == 0])
    order = []
    
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
                
    return order if len(order) == len(graph) else []


if __name__ == "__main__":
    dag = {'A': ['C'], 'B': ['C', 'D'], 'C': ['E'], 'D': [], 'E': []}
    print(topological_sort(dag))  # ['A', 'B', 'C', 'D', 'E']
