# The merchant tranaction audit

A payment processing company is auditing the daily transactions of a merchant.
Each day, the merchant has a net transaction amount. A positive value represents money receieved, while a negative value represents refunds or losses.

The auditing team wants to investigate periods during which the merchants total net transaction was exactly K.

However there are two conditions
- Each period must consist of consecutive days
- Different perods my overlap and every valid period must be counted separately

Given an array of daily transaction amounts and an integer K, determine how many different periods have a total net transaction amount exactly equal to K

Example

transactions = [2, -1, 2, 3]
K = 3

Output
2

## Solution

For this problem, we need to find the counts of subarrays (consecutive days) of transactions where the sum of the amounts equals to K

Here is how I will approx solving this problem. 
- I would use a dictionary where key would be sum and value would be the count we have seen for the sum. I would also maintaing a count result variable initialized to 0
- I would loop over the transaction list and maintain a running sum of transactions. 
- When the sum equals k, I would increment the count result variable.
- At each step in the loop, I would see if I have seen (running_sum - K) in the dictionary, if yes, I would increment count by the value for (running_sum - K) in the dictionary
- I would insert the count for running_sum in the dictionary
- At the end, I would return the count result variable

Here I have used the concept of prefix sum. I maintain a running sum of transactions. So if lets say we have a running sum X till index j and we have seen running sum X - K till index i, then the sum of subarray from index i to j would be X - (X - K) = K. So, thats why we increment count by (running_sum - K) from the dictionary

## Time complexity
- It will take O(N) time to loop over N transactions, dictionary operations will take O(1) time

## Space complexity
- O(D) where D is the total distinct sums for the transaction list