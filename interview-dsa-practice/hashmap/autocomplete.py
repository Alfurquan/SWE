from typing import List, Dict
import string

class Node:
    def __init__(self):
        self.children: Dict[str, 'Node'] = {}
        self.actual_word = None
        self.endofword = False

    def add_child(self, child: str):
        self.children[child] = Node()

    def has_child(self, child: str) -> bool:
        return child in self.children

    def get_child(self, child: str) -> 'Node':
        return self.children[child]

class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, word: str, actual_word: str):
        current = self.root

        for letter in word:
            if not current.has_child(letter):
                current.add_child(letter)

            current = current.get_child(letter)

        current.endofword = True
        current.actual_word = actual_word

    def search(self, prefix: str, limit: int) -> List[str]:
        if not prefix:
            return []

        result: List[str] = []
        last_node = self.find_last_node(prefix)

        self.collect_results(last_node, result, limit)

        return result

    def find_last_node(self, prefix: str) -> Node | None:
        current = self.root

        for letter in prefix:
            if not current.has_child(letter):
                return None

            current = current.get_child(letter)

        return current

    def collect_results(self, node: Node | None, result: List[str], limit: int):
        if node is None:
            return 

        if len(result) == limit:
            return

        if node.endofword:
            result.append(node.actual_word)

        for letter in string.ascii_lowercase:
            if node.has_child(letter):
                self.collect_results(node.get_child(letter), result, limit)

class Autocomplete:
    def __init__(self, services: List[str]):
        self.trie = Trie()

        for service in services:
            self.trie.insert(service.lower(), service)

    def search(self, prefix: str, limit: int) -> List[str]:
        return self.trie.search(prefix.lower(), limit)