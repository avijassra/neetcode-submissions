import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        count = Counter(tasks)
        min_heap = [-val for val in count.values()]
        heapq.heapify(min_heap)
        q = deque([])
        steps = 0

        while min_heap or q:
            steps += 1

            if len(q) > 0:
                t_count, t_idx = q[0]

                if steps > t_idx:
                    heapq.heappush(min_heap, t_count)
                    q.popleft()

            if len(min_heap) > 0:
                num = heapq.heappop(min_heap)
                if num + 1 < 0: q.append((num + 1, steps + n))

        return steps