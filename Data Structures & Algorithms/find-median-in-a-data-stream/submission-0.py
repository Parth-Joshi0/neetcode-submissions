import heapq

class MedianFinder:

    def __init__(self):
        self.heap_small = []
        self.heap_large = []

    def addNum(self, num: int) -> None:
        # Insert into the correct heap
        if not self.heap_small or num <= -self.heap_small[0]:
            heapq.heappush(self.heap_small, -num)
        else:
            heapq.heappush(self.heap_large, num)

        # Rebalance the heaps
        if len(self.heap_small) > len(self.heap_large) + 1:
            val = -heapq.heappop(self.heap_small)
            heapq.heappush(self.heap_large, val)

        elif len(self.heap_large) > len(self.heap_small) + 1:
            val = heapq.heappop(self.heap_large)
            heapq.heappush(self.heap_small, -val)


    def findMedian(self) -> float:
        if len(self.heap_small) > len(self.heap_large):
            return -self.heap_small[0]

        elif len(self.heap_large) > len(self.heap_small):
            return self.heap_large[0]

        return (-self.heap_small[0] + self.heap_large[0]) / 2
        