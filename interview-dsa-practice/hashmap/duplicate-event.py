from typing import Deque, Dict, Tuple
from collections import deque

class TelemetryEventDetection:
    def __init__(self, threshold: int = 600):
        self.events_to_accepted_time: Dict[str, int] = {}
        self.events: Deque[Tuple[int, str]] = deque()
        self.threshold = threshold

    def should_process(self, event_id: str, timestamp: int) -> bool:
        while self.events and timestamp - self.events[0][0] > self.threshold:
            _, expired_event_id = self.events.popleft()
            self.events_to_accepted_time.pop(expired_event_id)

        if event_id not in self.events_to_accepted_time:
            self.events_to_accepted_time[event_id] = timestamp
            self.events.append((timestamp, event_id))
            return True

        if timestamp - self.events_to_accepted_time[event_id] > self.threshold:
            self.events_to_accepted_time[event_id] = timestamp
            self.events.append((timestamp, event_id))
            return True

        return False