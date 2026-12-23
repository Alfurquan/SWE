from typing import List, Tuple, Iterator, Iterable
import heapq

class LogEventsMerger:
    def merge_log_events(self, streams: List[List[Tuple[int, str]]]) -> List[Tuple[int, str]]:
        min_heap: List[Tuple[int, int, int, str]] = []

        for index in range(len(streams)):
            if not streams[index]:
                continue

            stream = streams[index]

            min_heap.append((stream[0][0], index, 0, stream[0][1]))

        heapq.heapify(min_heap)

        result: List[Tuple[int, str]] = []

        while min_heap:
            time, stream_index, log_index, log = heapq.heappop(min_heap)

            result.append((time, log))

            if log_index + 1 < len(streams[stream_index]):
                log = streams[stream_index][log_index + 1]
                heapq.heappush(min_heap, (log[0], stream_index, log_index + 1, log[1]))

        return result

    def merge_log_events_iterator(self, streams: List[List[Tuple[int, str]]]) -> Iterator[Tuple[int, str]]:
            min_heap: List[Tuple[int, int, int, str]] = []
    
            for index in range(len(streams)):
                if not streams[index]:
                    continue
    
                stream = streams[index]
    
                min_heap.append((stream[0][0], index, 0, stream[0][1]))
    
            heapq.heapify(min_heap)
    
    
            while min_heap:
                time, stream_index, log_index, log = heapq.heappop(min_heap)
    
                yield (time, log)
    
                if log_index + 1 < len(streams[stream_index]):
                    log = streams[stream_index][log_index + 1]
                    heapq.heappush(min_heap, (log[0], stream_index, log_index + 1, log[1]))

    def merge_log_events_lazy(self, streams: Iterator[Iterator[Tuple[int, str]]]) -> Iterator[Tuple[int, str]]:
        min_heap: List[Tuple[int, int, Iterator, str]] = []

        for index, stream in enumerate(streams):
            try:
                first_log = next(stream)
                min_heap.append((first_log[0], index, stream, first_log[1]))
            except StopIteration:
                print("Stream is empty, continuing to next stream")
                continue

        heapq.heapify(min_heap)

        while min_heap:
            time, index, stream, log = heapq.heappop(min_heap)

            yield (time, log)

            try:
                log = next(stream)
                heapq.heappush(min_heap, (log[0], index, stream, log[1]))
            except StopIteration:
                print("Stream is empty, skipping it..")
                continue