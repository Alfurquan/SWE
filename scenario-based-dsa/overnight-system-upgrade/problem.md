# Overnight System Upgrade

A multinational bank is planning a major upgrade of its internal IT infrastructure. The upgrade consistes of N independent tasks numbered from 0 to N - 1.

Sone tasks depend on the successful completion of other tasks.
The engineering team must follow these rules

- A task can start only after all its required tasks have been completed.
- Tasks without any pending requirement can be processed immediately
- A task may depend on multiple other tasks
- Every task needs to be completed exactly once.

You are given a list of tasks dependencies, where each pair [A, B] indicates that tasks B must be completed before task A.
Determine if its possible to complete all N upgrade tasks while satisfying every depedency.

## Solution

I would model the above problem as a directed graph where tasks represents the nodes of the graph and dependencies represent the directed edges between the nodes.

It will not be possible to complete all the N upgrade tasks if the dependencies between them form a cycle, lets say A depends on B and B depends on C and C depends on A. So this will form a cycle where each task would wait for another to complete and would be stuck.

I would use Kahn's topological sort algorithm here to determine whether it would be possible to complete all the N upgrade tasks.

Now here for each task, we would compute the indegree which determines how many tasks it depends on to complete. A task would indegree 0 means it is not dependent on any task and can be processed immediately. 

Here is a high level algorithm for the approach

- Initialize an adj_list to hold task -> list of its prerequisites.
- Initialize indegree dict to store task -> indegree count, initially initialized to 0 for all tasks
- Initialize queue to store tasks as they get processed and a processed_count variable to count the no of tasks processed
- From the dependencies list, update the adj_list for the tasks.
- Loop over the adj_list and update the indegree for each task
- Loop over all tasks, for each task whose indegree is 0, it means it can be processed, so put it the queue.
- Run a while loop while queue is not empty
    - pop a task from the queue
    - increment processed_count by 1
    - for each of its dependency dep
        - decrement the dep indegree by 1
        - if indegree of dep goes to 0
            - add it to the queue
- At the end if processed_count is equal to N, return True else return False

Processed count here tracks the count of tasks that have been processed. If its not equals to N, it means some of tasks indegree did not go to zero, they were not added to the queue and hence not processed. This can happen in case of cycles as each task would wait for another to finish.

Lets take an example graph to explain this

Lets consider this graph
A -> B -> C -> D -> C

- Here indegree of A would be 0, B would be 1, C would be 2 and D would be 1. Initially processed_count would be 0
- Now A's indegree is 0, it can be processed immediately, hence added to the queue.
- Now we process using while loop till queue is not empty
    - We pop A
    - Increment processed_count to 1
    - Its dpendent is B, so we decrement B's indegree from 1 to 0
    - Since B's indegree is 0, put it the queue

    - pop B
    - Incremenet processed_count to 2
    - Its dependent is C, so we decrement C's indegree from 2 to 1
    - Since C's indegree is not 0, we do not put it to the queue
- The while loop terminates as the queue becomes empty
- Here processed_count is 2 but no of tasks are 4. So we return False in this case which is expected as there is a cycle between C and D

Now if we remove the edge from D to C, C's indegree would be 1, it would turn to 0 when we process B's edges. So it will be enqueued to the queue, it will get processed and ultimately D will also get processed. In this case processed_count would be equal to no of tasks which is 4. Hence we return True

## Time complexity

- O(V + E) for creating adj_list as we traverse each task and its dependencies once. Here V = no of tasks and E = total no of edges. We do not multiply V by E here as we do not traverse E edges for each task. We traverse a total of E edges not E edges per task.
- O(V) for indegree initialization
- O(V + E) for indegree update and queue insertion
- O(V + E) for the while loop. In the while lopp we enqueue and dequeue each task once and we traverse its edges exactly once. So the while loop runs V times at max and the for loop for traversing the edges of the tasks runs a total of E times.
- Total time complexity - O(V) + O(V + E) + O(V + E) + O(V + E) = O(V) + O(V + E)

## Space complexity

- O(V) for indegree dict, queue
- O(V + E) for adj_list

