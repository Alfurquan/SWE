# Smart warehouse activation

A logistic company operates a smart warehouse equipped with wireless sensors. The sensors are arranged in a rectangular grid to monitor inventory and equipment.

After a system maintainence operation, some sensors are already active while others are waiting to be activated.

The company uses a decentralized activation mechanism

- Evey active sensor can activate immediately adjacent inactive sensors
- Sensors can communicate in 4 directions - up, down, left and right
- All active sensors initiate activation simultaneoulsy
- A newly activated sensor can start activating its neighbors in the following minute
- Some cells can be empty, so no activations can pass through them

You are given a 2D Grid representing the warehouse

- 0: Empty cell
- 1: Inactive sensors
- 2: Active sensors

Determine the minimum number of mins to activate all the sensors, -1 if not possible

## Answer

I would approach this problem as a graph problem where the cells are the nodes of the graph and its connected to 4 adjacent neigboring cells via edges.
I would run BFS from all active sensors and try to activate the neighboring sensors in a level wise manner. I have chosen BFS here as BFS helps traverse a graph in a level wise manner and helps in finding the shortest distance from a cell to another cell along its path as it traverses the graph level wise. Each level represents one minute because a newly activated sensor can only activate its neighbors in the following minute. The minimum time is the maximum shortest-path distance from any initially active sensor to a reachable inactive sensor. Multi-source BFS computes these distances simultaneously.

Here is how I would approach solving this
- I would initialize a queue to hold the cells for BFS, a time veriable to denote the time passed as we traverse the graph via BFS, a inactive_count variable to zero to hold the count of all inactive cells, a visited list to track the visited cells as we traverse via BFS
- I would loop over all the cells in the grid, if cell is 1, I would increment inactive_count, if its 2, I would insert the cell to the queue
- I would loop either till queue is not empty and inactive_count is not zero
- During each loop, I would traverse the cells in the queue level by level, incrementing time for each level
- At the end of the loop, I would return -1 if inactive_count is still not zero, else would return time.

## Time complexity

- Loop to initialize queue and inactive_count and visited list would take O(rows * cols) time
- BFS can run at a max of (rows * cols) time as each cell is inserted and popped from the queue once and in the worst case all the cells need to be traversed. (This is an upper bound as the BFS also depends on inactive_count var)
- So overall complexity would be O(rows * cols) as an upper bound.

## Space complexity

- O(rows * cols) for queue, visited list