def dfs_bfs(verticies, edges):
    ## Task 1
    # Determine if the graph is directed or undirected
    if verticies == edges:
        print("The graph is undirected.\n")
    else:
        print("The graph is directed.\n")

    ## Task 2
    # Calculate the degree of each vertex
    degree = 0
    for i in range(len(verticies)):
        for j in range(len(edges)):
            if verticies[i] in edges[j]:
                degree += 1
        print("The degree of vertex", verticies[i], "is", degree)
        degree = 0

    ## Task 3
    # Find a path from vertex A to vertex D
    start = "A"
    end = "D"
    path = []
    stack = [(start, [start])]
    while stack:
        (vertex, current_path) = stack.pop()
        for edge in edges:
            if vertex in edge:
                next_vertex = edge[1] if edge[0] == vertex else edge[0]
                if next_vertex not in current_path:
                    if next_vertex == end:
                        path = current_path + [next_vertex]
                        break
                    else:
                        stack.append((next_vertex, current_path + [next_vertex]))
        if path:
            break
    if path:
        print("\nThe path from vertex A to vertex D is\n", path)
    else:
        print("\nNo path found from vertex A to vertex D\n")

    ## Task 4
    # Check for the presence of any cycles in the graph
    cycle = False
    for i in range(len(edges)):
        if edges[i][0] == edges[i][1]:
            cycle = True
    if cycle == True:
        print("\nThere is a cycle in the graph.\n")
    else:
        print("\nThere is no cycle in the graph.\n")

    ## Task 5
    # Perform Depth-First Search starting from vertex A
    # List the order in which vertices are visited
    visited = []
    stack = []
    stack.append("A")
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.append(vertex)
            for i in range(len(edges)):
                if vertex in edges[i]:
                    stack.append(edges[i][1])
    print("The order in which vertices are visited during Depth-First Search is", visited)

    ## Task 6
    # Perform Breadth-First Search starting from vertex A
    # List the order in which vertices are visited
    visited = []
    queue = []
    queue.append("A")
    while queue:
        vertex = queue.pop(0)
        if vertex not in visited:
            visited.append(vertex)
            for i in range(len(edges)):
                if vertex in edges[i]:
                    queue.append(edges[i][1])
    print("\nThe order in which vertices are visited during Breadth-First Search is", visited)
# Test the function with the following graph
verticies = ["A", "B", "C", "D", "E"]
edges = [["A", "B"], ["B", "C"], ["C", "D"], ["D", "E"], ["E", "A"]]
print(dfs_bfs(verticies, edges))