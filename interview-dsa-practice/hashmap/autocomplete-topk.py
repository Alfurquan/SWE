from typing import List, Dict
import heapq
import string

class Node:
    def __init__(self):
        self.children: Dict[str, 'Node'] = {}
        self.endofword = False
        self.usage_counts = 0
        self.actual_word = None

    def add_child(self, child: str):
        self.children[child] = Node()

    def has_child(self, child: str) -> bool:
        return child in self.children

    def get_child(self, child: str) -> 'Node' | None:
        return self.children.get(child, None)

class Result:
    def __init__(self, word: str, actual_word: str, count: int):
        self.word = word
        self.actual_word = actual_word
        self.count = count

    def __lt__(self, other: 'Result'):
        if self.count != other.count:
            return self.count < other.count

        return other.word < self.word

class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, word: str, actual_word: str, usage_counts: int):
        current = self.root

        for letter in word:
            if not current.has_child(letter):
                current.add_child(letter)

            current = current.get_child(letter)

        current.endofword = True
        current.actual_word = actual_word
        current.usage_counts = usage_counts

    def search(self, prefix: str, limit: int) -> List[str]:
        result: List[str] = []
        min_heap: List[Result] = []

        last_node = self.find_last_node(prefix)

        self.collect_words(last_node, prefix, min_heap, limit)

        while min_heap:
            popped_res = heapq.heappop(min_heap)
            result.append(popped_res.actual_word)

        result.reverse()
        return result

    def update_count(self, word: str, count: int):
        last_node = self.find_last_node(word)

        if last_node is not None:
            last_node.usage_counts = count

    def find_last_node(self, prefix: str) -> Node | None:
        current = self.root

        for letter in prefix:
            if not current.has_child(letter):
                return None

            current = current.get_child(letter)

        return current

    def collect_words(self, node: Node, word: str, min_heap: List[Result], limit: int):
        if not node:
            return

        if node.endofword:
            result = Result(word, node.actual_word, node.usage_counts)
            heapq.heappush(min_heap, result)

            if len(min_heap) > limit:
                heapq.heappop(min_heap)

        for child_item in node.children.items():
            self.collect_words(child_item[1], word + child_item[0], min_heap, limit)

class TopKAutocomplete:
    def __init__(self, services: List[str], usage_counts: Dict[str, int]):
        self.trie = Trie()

        for service in services:
            self.trie.insert(service.lower(), service, usage_counts.get(service, 0))

    def search(self, prefix: str, limit: int) -> List[str]:
        return self.trie.search(prefix.lower(), limit)