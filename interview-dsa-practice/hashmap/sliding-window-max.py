from typing import List, Deque
from collections import deque

class RollingPeakCpuUtilization:
    def get_peak_utilization(self, cpu_usage: List[int], k: int) -> List[int]:
        if not cpu_usage:
            return []

        if k <= 0:
            raise ValueError("Value of k cannot be less than or equal to 0")

        if k > len(cpu_usage):
            return []

        n = len(cpu_usage)
        queue: Deque[int] = deque()
        index = 0
        result: List[int] = []

        while index < k:
            while queue and cpu_usage[queue[-1]] < cpu_usage[index]:
                queue.pop()

            queue.append(index)
            index += 1

        while index < n:
            result.append(cpu_usage[queue[0]])

            while queue and index - queue[0] >= k:
                queue.popleft()

            while queue and cpu_usage[index] > cpu_usage[queue[-1]]:
                queue.pop()

            queue.append(index)
            index += 1

        result.append(cpu_usage[queue[0]])
        return result