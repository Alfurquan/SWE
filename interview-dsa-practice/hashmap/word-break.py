from typing import List, Dict, Set

class LogMessageSegmentation:
    def can_segment(self, log: str, tokens: List[str]) -> bool:
        if not log or not tokens:
            return False
        
        token_set = set(tokens)

        mem: Dict[int, bool] = {}

        return self.can_break(log, 0, token_set, mem)

    def can_break(self, log: str, index: int, tokens: Set[str], mem: Dict[int, bool]) -> bool:
        if index == len(log):
            return True

        if index in mem:
            return mem[index]

        for i in range(index, len(log)):
            word = log[index: i + 1]
            if word in tokens and self.can_break(log, i + 1, tokens, mem):
                mem[index] = True
                return mem[index]

        mem[index] = False
        return mem[index]