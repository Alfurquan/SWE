from typing import List

class PaintHouse:
    def get_min_cost(self, costs: List[List[int]]) -> int:
        if not costs:
            return 0

        n = len(costs)
        k = len(costs[0])

        min_cost: List[int] = [0] * k
        first_min = float('inf')
        second_min = float('inf')

        for color in range(k):
            min_cost[color] = costs[0][color]
            if min_cost[color] < first_min:
                second_min = first_min
                first_min = min_cost[color]

            elif min_cost[color] < second_min:
                second_min = min_cost[color]
                
        for i in range(1, n):
            min_cost_temp = [0] * k
            for paint_color in range(k):
                min_costing = first_min if first_min != min_cost[paint_color] else second_min
                min_cost_temp[paint_color] = costs[i][paint_color] + min_costing

            first_min = float('inf')
            second_min = float('inf')

            for color in range(k):
                min_cost[color] = min_cost_temp[color]

                if min_cost[color] < first_min:
                    second_min = first_min
                    first_min = min_cost[color]
                
                elif min_cost[color] < second_min:
                    second_min = min_cost[color]

        return min(min_cost)