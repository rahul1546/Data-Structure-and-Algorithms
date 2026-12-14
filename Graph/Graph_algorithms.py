from collections import deque
import sys
import heapq

class Graphs:

    def __init__(self, graph):
        self.graph = graph
        self.vertices = len(graph)


    # Kahn's algorithm: Used for topological sorting using BFS
    # Works on DAGs (Directed Acyclic Graph) only
    def kahns_algo(self):
        in_degree = [0] * self.vertices

        # count the indegree for each vertex
        for node in self.graph:
            for neighbour in self.graph[node]:
                in_degree[neighbour]+=1

        q = deque()

        # append nodes with zero indegree in the queue
        for i in range(len(in_degree)):
            if in_degree[i] == 0:
                q.append(i)

        result = list()

        # for every node in the queue, visits it's neighbours and decrement their
        # indegree by one. If indegree of any node reaches 0, append it to the queue.
        while q:
            curr_node = q.popleft()
            result.append(curr_node)

            # using get() incase a key does not exist in the range 0 to n-1
            for neighbour in self.graph.get(curr_node,[]):
                in_degree[neighbour]-=1

                if in_degree[neighbour] == 0:
                    q.append(neighbour)

        if len(result)!= self.vertices:
            return []

        return result

    # A greedy algo used to find the shortest distance from a source node to all other nodes
    # works with positive weighted graphs
    # uses the concept of edge relaxation along with priority queue
    def dijkstras_algo(self, src_node):
        dist = [sys.maxsize] * self.vertices
        dist[src_node] = 0

        pq = []
        heapq.heappush(pq, (dist[src_node], src_node))

        while pq:
            distance, node = heapq.heappop(pq)
            for neighbour, weight in enumerate(self.graph[node]):
                if weight > 0:
                    if dist[neighbour] > distance + weight:
                        dist[neighbour] = distance + weight
                        heapq.heappush(pq, (dist[neighbour], neighbour))

        return dist

    # In case of negative weights, we use bellman ford algorithm (Dynamic Programming algo)
    # does not work in negative weight cycle
    # the shortest path between two vertices can have at most v-1 vertices
    # otherwise it would result into a cycle
    def bellman_ford_algo(self, src_node):
        vertices = set()
        for u,v,_ in self.graph:
            vertices.add(u)
        self.vertices = len(vertices) + 1

        dist = [sys.maxsize] * self.vertices
        dist[src_node] = 0

        for i in range(self.vertices - 1):
            for u, v, weight in self.graph:
                    if dist[u] != sys.maxsize and dist[v] > dist[u] + weight:
                        dist[v] = dist[u] + weight

        return dist



