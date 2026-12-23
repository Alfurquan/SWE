from typing import List, Tuple

class Task:
    def __init__(self, start: int, end: int, priority: int):
        self.start = start
        self.end = end
        self.priority = priority

class MaintainenceWindow:
    def get_max_priority(self, tasks: List[Task]) -> Tuple[int, List[Task]]:
        n = len(tasks)

        if n == 0:
            return (0, [])

        tasks.sort(key=lambda task: task.end)

        dp: List[int] = [0] * (n + 1)
        taken: List[bool] = [False] * (n + 1)
        prev: List[int] = [0] * (n + 1)

        for index in range(1, n + 1):
            x = self.find(tasks, 0, index - 1, tasks[index - 1].start)
            take = dp[x] + tasks[index - 1].priority
            skip = dp[index - 1]

            if take > skip:
                dp[index] = take
                taken[index] = True
                prev[index] = x
            else:
                dp[index] = skip

        selected: List[Task] = []
        i = n

        while i > 0:
            if taken[i]:
                selected.append(tasks[i - 1])
                i = prev[i]
            else:
                i = i - 1

        selected.reverse()

        return (dp[n], selected)

    def find(self, tasks: List[Task], start: int, end: int, target: int) -> int:
        while start <= end:
            mid = start + (end - start) // 2

            if target >= tasks[mid].end:
                start = mid + 1
            else:
                end = mid - 1

        return start

