class GraphColoring:
    def __init__(self):
        self.V = 0
        self.num_of_colors = 0
        self.color = []
        self.graph = []
        self.solution_found = False
    
    def is_possible(self, v, c):
        for i in range(self.V):
            if self.graph[v][i] == 1 and c == self.color[i]:
                return False
        return True
    
    def solve(self, v):
        if v == self.V:
            self.solution_found = True
            return True
        
        for c in range(1, self.num_of_colors + 1):
            if self.is_possible(v, c):
                self.color[v] = c
                if self.solve(v + 1):
                    return True
                self.color[v] = 0
        
        return False
    
    def graph_color(self, graph, num_of_colors):
        self.V = len(graph)
        self.num_of_colors = num_of_colors
        self.graph = graph
        self.color = [0] * self.V
        self.solution_found = False
        
        if self.solve(0):
            self.display()
        else:
            print(f"Coloring Not Possible with {num_of_colors} Colors")
    
    def display(self):
        print(f"Coloring Possible with {self.num_of_colors} Colors")
        print(f"Color Assignment: {self.color}")


def main():
    N, M, K = map(int, input().split())
    
    graph = [[0] * N for _ in range(N)]
    
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u][v] = 1
        graph[v][u] = 1
    
    gc = GraphColoring()
    gc.graph_color(graph, K)


if __name__ == "__main__":
    main()