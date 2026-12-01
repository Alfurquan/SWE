from typing import List
import math

class FactoryDeadline:
    def min_inspection_rate(self, batches: List[int], h: int) -> int:
        start = 1
        end = max(batches)

        ans = -1

        while start <= end:
            mid = start + (end - start) // 2

            if self.is_possible(batches, mid, h):
                ans = mid
                end = mid - 1
            else:
                start = mid + 1

        return ans

    def is_possible(self, batches: List[int], rate: int, total_time: int) -> bool:
        time = 0

        for batch in batches:
            time += math.ceil(batch / rate)

        return time <= total_time