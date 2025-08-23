def extract_cycle(adj_list, start):
    def dfs(node, path, visited, recStack):
        visited[node] = True
        recStack[node] = True
        path.append(node)

        for neighbor in adj_list[node]:
            if not visited[neighbor]:
                if dfs(neighbor, path, visited, recStack):
                    return True
            elif recStack[neighbor]:
                cycle_start_index = path.index(neighbor)
                cycle.extend(path[cycle_start_index:])
                cycle.append(neighbor)
                return True
            
        recStack[node] = False
        path.pop()
        return False

    visited = [False] * len(adj_list)
    recStack = [False] * len(adj_list)
    cycle = []

    if dfs(start, [], visited, recStack):
        return cycle
    else:
        return []
    
adj = [
    [1, 3],
    [2],
    [4],
    [],
    [0, 3],
    [2]
    ]

print(extract_cycle(adj, 0))
print(extract_cycle(adj, 1))
print(extract_cycle(adj, 3))