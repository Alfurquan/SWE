from typing import List, Dict, Set
from collections import defaultdict

class DependencyImpactAnalyzer:
    def get_impacted_services(self, dependencies: list[tuple[str, str]], failed_services: List[str]) -> List[str]:
        if not dependencies:
            return []

        if not failed_services:
            return []

        adj_list: Dict[str, List[str]] = defaultdict(list)
        visited: Set[str] = set()
        result: Set[str] = set()
        failed_set = set(failed_services)

        for dependency in dependencies:
            adj_list[dependency[1]].append(dependency[0])

        for failed_service in failed_services:
            self.dfs(failed_service, adj_list, visited, result, failed_set)

        return list(result)

    def dfs(self, service: str, adj_list: Dict[str, List[str]], visited: Set[str], result: Set[str], failed_set: Set[str]) -> None:
        visited.add(service)

        if service not in failed_set:
            result.add(service)

        for next_service in adj_list[service]:
            if next_service not in visited:
                self.dfs(next_service, adj_list, visited, result, failed_set)