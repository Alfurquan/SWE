from typing import List, Dict, Deque, Set
from collections import deque, defaultdict

class ServiceDependency:
    def get_dependency_order(self, sequences: List[List[str]], services: List[str]) -> List[str]:
        if not services:
            return []

        adj_list: Dict[str, Set[str]] = defaultdict(set)
        indegree: Dict[str, int] = {service: 0 for service in services}
        queue: Deque[str] = deque()
        result: List[str] = []

        for sequence in sequences:
            index = 0
            while index < len(sequence) - 1:
                adj_list[sequence[index]].add(sequence[index + 1])
                index += 1

        for service in adj_list:
            for next_service in adj_list[service]:
                indegree[next_service] = indegree.get(next_service) + 1

        for service in indegree:
            if indegree[service] == 0:
                queue.append(service)

        while queue:
            service = queue.popleft()

            result.append(service)

            for next_service in adj_list[service]:
                indegree[next_service] -= 1
                if indegree[next_service] == 0:
                    queue.append(next_service)

        return [] if len(result) != len(services) else result