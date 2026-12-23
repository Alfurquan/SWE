# Datacenter Maintainence Window

A cloud computing company operates a large datacenter containing thousands of server racks arranged in a single row.

During a scheduled maintainence window, the engineering team can temporarily shutdown selected racks to perform critical maintainence

Each rack has an estimated maintainence benefit score, representing the value of performing maintainence on that rack.

However the company must follow these contraints

- Two immediatelcy adjacent racks cannot be shutdown during the same maintainence window
- Non adjacent racks can be maintained during the same window
- Each rack can be selected at most once
- The company may choose any no of racks, including None

Given an array benefits where benefits[i] represents the maintainence benefit of rack i, deteremine the maximum total benefit that can be achieved.

Example

benefits = [5, 1, 8, 9, 4]

Output 
17

## Solution

I would solve this problem using dynamic programming. I would maintain a DP array of length N.
Initialization

dp[0] = benefits[0]
dp[1] = max(benefits[0], benefits[1])

Here dp[i] = maximum total benefit we can achieve by considering racks from index 0 through index i.

for each benefit i, we have two choices
- include it if previous one not included
- exclude it and take the previous one

We take the max of this and store it in dp[i]
So dp[i] = max(benefits[i] + dp[i - 2], dp[i - 1])

At the end dp[n - 1] stores the max benefits we can achieve by taking n racks and would be our answer.

## Time complexity

- O(N) for the for loop

## Space complexity

- O(N) for dp array