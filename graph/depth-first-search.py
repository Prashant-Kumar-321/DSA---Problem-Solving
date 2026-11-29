from pathlib import Path
import sys

current_folder = Path(__file__).resolve().parent
sys.stdout = open(current_folder / 'output.txt', 'w')
sys.stdin = open(current_folder / 'input.txt', 'r')

def visit(graph: list[list[int]], curr_node: int, parent: list[int], visited: list[bool]): 
    # For all outgoing neighbours of curr_node
    for neigh in graph[curr_node]: 
        if not visited[neigh]: 
            parent[neigh] = curr_node
            visited[neigh] = True
            print(neigh, end=" ")
            visit(graph, neigh, parent, visited)

def depth_first_search(graph: list[list[int]], source: int): 
    parent = [None] * len(graph)
    visited = [False] * len(graph)

    parent[source] = None
    visited[source]  = True

    print(source, end=" ")

    visit(graph, source, parent, visited)


def solution() -> None:
    vertices = int(input())
    graph = [[]] * vertices

    for i in range(vertices): 
        adj_list = input()

        if not adj_list: 
            continue

        adj_list = list(map(int, adj_list.split()))
        graph[i] = adj_list

    depth_first_search(graph, 0)


if __name__ == "__main__":
    solution()