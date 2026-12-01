from typing import List, Deque, Dict
from collections import deque, defaultdict

class OvernightSystemUpgrade:
    def is_possible(self, n: int, dependencies: List[List[int]]) -> bool:
        indegree: Dict[int, int] = {i:0 for i in range(n)}
        processed_count = 0
        queue: Deque[int] = deque()

        adj_list: Dict[int, List[int]] = defaultdict(list)
        for dependency in dependencies:
            adj_list[dependency[1]].append(dependency[0])

        for task in adj_list:
            for dep in adj_list[task]:
                indegree[dep] += 1

        for task in range(n):
            if indegree[task] == 0:
                queue.append(task)

        while queue:
            task = queue.popleft()
            processed_count += 1

            for next_task in adj_list[task]:
                indegree[next_task] -= 1

                if indegree[next_task] == 0:
                    queue.append(next_task)

        return True if processed_count == n else False