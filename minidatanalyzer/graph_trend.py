def build_graph(arr):
    graph = {i: [] for i in range(len(arr))}
    for i in range(len(arr) - 1):
        if arr[i+1] > arr[i]:
            graph[i].append(i+1)
    return graph

def dfs(node, graph, memo):
    if node in memo:
        return memo[node]
    
    max_length = 1
    for neighbor in graph[node]:
        length = 1 + dfs(neighbor, graph, memo)
        max_length = max(max_length, length)
    
    memo[node] = max_length
    return max_length

def longest_trend_graph(arr):
    graph = build_graph(arr)
    memo = {}
    max_trend = 0
    start_node = 0

    for node in graph:
        length = dfs(node, graph, memo)
        if length > max_trend:
            max_trend = length
            start_node = node

    end_node = start_node + max_trend - 1
    return max_trend, start_node, end_node