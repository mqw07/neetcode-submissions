class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Strategy: BFS Over pacific AND altantic sets, return the intersection of both

        from collections import deque

        height, width = len(heights), len(heights[0])

        atlantic_queue = deque(
        [(height - 1, c) for c in range(width)]
        + [(r, width - 1) for r in range(height)]
        )
        pacific_queue = deque(
        [(0, c) for c in range(width)]
        + [(r, 0) for r in range(height)]
        )

        seen_p = set(pacific_queue)
        seen_a = set(atlantic_queue)

        neighbors = {(1, 0), (0, 1), (-1, 0), (0, -1)}

        # Iterate over Pacific set
        while atlantic_queue:
            r, c = atlantic_queue.popleft()

            for neighbor in neighbors:
                dr, dc = neighbor
                if (
                    (r + dr, c + dc) not in seen_a and
                    0 <= r + dr < height and
                    0 <= c + dc < width and 
                    heights[r + dr][c + dc] >= heights[r][c]
                ):
                    atlantic_queue.append((r + dr, c + dc))
                    seen_a.add((r + dr, c + dc))

        # Iterate over Atlantic set
        while pacific_queue:
            r, c = pacific_queue.popleft()

            for neighbor in neighbors:
                    dr, dc = neighbor
                    if (
                        (r + dr, c + dc) not in seen_p and
                        0 <= r + dr < height and
                        0 <= c + dc < width and 
                        heights[r + dr][c + dc] >= heights[r][c]
                    ):
                        pacific_queue.append((r + dr, c + dc))
                        seen_p.add((r + dr, c + dc))
         
        return list(seen_p.intersection(seen_a))
                        
