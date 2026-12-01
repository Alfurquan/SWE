from typing import List

class CloudTrafficMonitoringSystem:
    def get_wait_time(self, requests: List[int]) -> List[int]:
        wait: List[int] = [0] * len(requests)
        stack: List[int] = []

        for index in range(len(requests)):
            while stack and requests[index] > requests[stack[-1]]:
                popped_index = stack.pop()
                wait[popped_index] = index - popped_index

            stack.append(index)

        return wait