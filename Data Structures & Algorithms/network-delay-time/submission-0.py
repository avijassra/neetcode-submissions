import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        path = { i: [] for i in range(n+1)}
        
        for s, t, d in times:
            path[s].append((t, d))

        heap = [(0, k)]
        dist = { k: 0 }

        while heap:
            time, node = heapq.heappop(heap)

            if time > dist.get(node, float('inf')):
                continue

            for nei, w in path[node]:
                nt = time + w

                if nt < dist.get(nei, float('inf')):
                    dist[nei] = nt
                    heapq.heappush(heap, (nt, nei))

        return -1 if len(dist) < n else max(dist.values())