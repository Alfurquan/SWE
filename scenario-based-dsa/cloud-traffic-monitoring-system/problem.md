# The cloud traffic monitoring system

A cloud infrastructure company operates a large scale API platform that handles millions of requests/day

To analyze traffic fluctuations, its monitoring system records the number of incoming API requests per minute.
The engineering team wants to identify how long it takes for traffic to exceed the level recorded at each minute.

The system must follow these rules

- For every minute, find the earliest future minute when the request count is strictly grater than the current count
- Return the number of minutes the system must wait to reach that higher traffic level
- If no higher traffic level occurs in future return 0
- Two minutes having equal request count do not qualify as an increase

Given an array requests, where requests[i] represents the number of API requests at minute i, return an array wait where wait[i] indicates how many minutes must pass before a strictly higher request count is observed.

Example

requests = [120, 150, 140, 140, 170, 160]

Output

wait = [1, 3, 2, 1, 0, 0]

## Solution

In this problem, I will first being with what we have been given. Here we have been gives requests array where requests[i] = no of API request at minute i and we need to return an array wait where wait[i] denotes the no of minuts to wait to see strictly increasing API request count than minute i.

A naive solution here would be to use two loops, out loop loops over all indices 0 to N - 1 where N = len(requests). The inner loop runs from index i + 1 to N - 1 for outer index i. For each sucn index j of innerc loop we check if requests[j] > requests[i], if its true we set wait[i] = j - i and break from inner loop. Wait array would be initialized to 0 for all i from 0 to N - 1.

This is a costly solution as it would take O(N ^ 2) time since for each request we need to traverse and check every other request.

We can optimize this by using a stack here. As we loop over indices in the requests array from 0 to N - 1, we keep storing them to the stack.
In the loop before storing them to the stack, we check while stack is not empty and requests[curr_index] > requests[stack[-1]]. This means the request represented by current index is the next higher request count for the index on top of the stack. So we pop index j from the stack and set wait[j] = i - j

In this way after the loop we return the wait array.

Why stack ?
We have chosen stack here as it gives O(1) time complexity for popping and checking an item at the top. Now since stack follows LIFO order and as we traverse the requests array from left to right, the element at the top of the stack denotes the previous element for the current element and in this way we can efficiently compute the next higher request count.

## Time complexity

- O(N) for looping over requests array. Even though there is a while loop inside the for loop, it does not run N time for each iteration of the for loop. It runs a total of N times as each request can be inserted and popped from the stack once. 

## Space complexity

- O(N) for stack and wait array
