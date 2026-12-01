# The factory deadline problem

A manufacturing company has received several batches of products that must undergo quality inspection before shipment.
There is only one inspection machine, and the company has exactly H hours to complete all inspections.

The one machine follows these rules -
- Each hour it can only inspect product from one batch
- It can inspect atmost K products per hour
- If a batch finishes early, the machine cannot start another batch until next hour
- An unfinished batch can be continued in subsequent hours.

The company wants to purchase the least powerful machine that can complete all the inpsections within the deadline

Your task: Give the number of products in each batch and the deadline H, determine the minimum value of K

Example

batches = [7, 12, 5]
H = 6

Output
K = 5

---

## Solution

I will use binary search here to solve this problem. We need to find the minimum value of K (This is rate of inspection of products/hour). We will binary search on possible values of K to see if all the products in all batches can be inspected within H hours.

Low bound = 1 (This is the lower bound for binary search, we can start with 1 product/hr)
High bound = max(batches) (This is the highest bound for binary search, basically we take the max product in any batch and treat it as the max rate)

We would binary search on possible values of inspection rate between low and high and if for any rate lets say x, we can inspect all the products in all batches within H hours, then we will be able to inspect for any higher value of rate as well (x + 1, x + 2, ..). This monotonicity property enables using binary search on the rate of product inpsection.
Once we find such a rate, we try minimizing the rate till the condition is satisfied (We are able to complete the inspection of all products in all batches within H hours). We return min such rate back.

## Time complexity

- Lets suppose N is the no of batches, M = max value of products in batches array. 
- Since we do binary search between 1 to max(batches), it takes O(log(M)) and in each search we loop over N elements in batches array, hence total time here is O(N * log(M))

## Space complexity

- O(1), no additional space 

## Better explanation

"I'll use binary search on the answer because we need to find the minimum inspection rate K.

The lower bound is 1, and the upper bound is the maximum batch size. At the upper bound, every batch can be completed within one hour, so the total time is the number of batches. If that exceeds the deadline, no solution exists.

For a candidate rate K, I'll calculate the time required for each batch using ceiling division, ceil(batch / K). I calculate this independently for each batch because the machine cannot switch to another batch during the same hour, even if the current batch finishes early.

I'll sum these individual times. If the total is at most H, the candidate rate is feasible.

The feasibility condition is monotonic: increasing K cannot increase the time required. Therefore, once a rate is feasible, every higher rate is also feasible.

I'll use binary search to find the first feasible rate, which gives us the minimum required inspection rate."