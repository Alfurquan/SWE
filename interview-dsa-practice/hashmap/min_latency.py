from typing import List, Dict, Tuple
from collections import defaultdict
import heapq

class NetworkGrid:
    def find_min_latency(self, edges: List[List[int]], source: int, destination: int) -> int:
        adj_list: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
        min_heap: List[Tuple[int, int]] = []
        latencies: Dict[int, int] = {}

        for edge in edges:
            adj_list[edge[0]].append((edge[1], edge[2]))

        heapq.heappush(min_heap, (0, source))
        latencies[source] = 0

        while min_heap:
            latency, server = heapq.heappop(min_heap)

            if latency > latencies[server]:
                continue

            if server == destination:
                return latency

            for neighbor, lat in adj_list[server]:
                if neighbor not in latencies or lat + latency < latencies[neighbor]:
                    heapq.heappush(min_heap, (lat + latency, neighbor))
                    latencies[neighbor] = lat + latency

        return -1