from typing import List, Dict

class MerchantTransactionAudit:
    def get_net_trnsaction(self, transactions: List[int], k: int) -> int:
        sum_to_count: Dict[int, int] = {}
        count = 0
        curr_sum = 0

        for transaction in transactions:
            curr_sum += transaction

            if curr_sum == k:
                count += 1

            if (curr_sum - k) in sum_to_count:
                count += sum_to_count[curr_sum - k]

            sum_to_count[curr_sum] = sum_to_count.get(curr_sum, 0) + 1

        return count