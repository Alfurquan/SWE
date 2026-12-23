from typing import List, Dict
import heapq

class Entry:
    def __init__(self, error_code: str, count: int):
        self.error_code = error_code
        self.count = count

    def __lt__(self, other: 'Entry') -> bool:
        if self.count != other.count:
            return self.count < other.count

        return other.error_code < self.error_code

class ErrorCodeAnalyzer:
    def get_top_k(self, error_codes: List[str], k: int) -> List[str]:
        if k <= 0:
            raise ValueError("Value of k cannot be less than or equal to 0")
        
        if not error_codes:
            return []

        freq: Dict[str, int] = {}

        for code in error_codes:
            freq[code] = freq.get(code, 0) + 1

        min_heap: List[Entry] = []

        for code in freq:
            heapq.heappush(min_heap, Entry(code, freq[code]))

            if len(min_heap) > k:
                heapq.heappop(min_heap)

        result: List[str] = []

        while min_heap:
            result.append(heapq.heappop(min_heap).error_code)

        result.reverse()
        return result

        
        