from pathlib import Path
import sys

current_folder = Path(__file__).resolve().parent
sys.stdout = open(current_folder / 'output.txt', 'w')
sys.stdin = open(current_folder / 'input.txt', 'r')

class Full_DFS_BFS:
    def __init__(self): 
        # Adjecency List representation
        self.graph = None
        self.connected_components = list() 

    def init_graph(self): 
        vertices = int(input())

        self.graph = [[]] * vertices

        for i in range(vertices): 
            adj_list = input()

            if not adj_list: 
                continue 

            self.graph[i] = list(map(int, adj_list.split()))

    def visit(self, vertex: int, visited: list[bool], vertices_connected_component: list[int]) -> None: 

        vertices_connected_component.append(vertex)

        for neigh in self.graph[vertex]: 
            if not visited[neigh]: 
                visited[neigh] = True 
                self.visit(neigh, visited, vertices_connected_component)


    def dfs(self): 
        """Run full DFS algorithm"""

        # Reset the connected_component
        self.connected_components = list()

        visited = [False] * len(self.graph)

        for vertex in range(len(self.graph)): 
            if not visited[vertex]:
                vertices_connected_component = list()

                visited[vertex] = True
                self.visit(vertex, visited, vertices_connected_component)
                self.connected_components.append(vertices_connected_component)

    def bfs(self): 
        ...

    def print_graph(self):
        print(self.graph)



def solution() -> None:
    full_dfs_bfs = Full_DFS_BFS() 
    full_dfs_bfs.init_graph()

    full_dfs_bfs.dfs()
    print(full_dfs_bfs.connected_components)
    # full_dfs_bfs.bfs()







if __name__ == "__main__":
    solution()