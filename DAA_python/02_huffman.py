import heapq
from itertools import count


def print_codes(node, code=""):
    if isinstance(node, str):
        print(node, ":", code or "0")
        return
    left, right = node
    print_codes(left, code + "0")
    print_codes(right, code + "1")


def huffman(chars, frequencies):
    order = count()
    heap = [(f, next(order), c) for c, f in zip(chars, frequencies)]
    heapq.heapify(heap)
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, next(order), (left, right)))
    if heap:
        print_codes(heap[0][2])

chars = ['A', 'B', 'C', 'D', 'E', 'F']
frequencies = [5, 9, 12, 13, 16, 45]
huffman(chars, frequencies)
# Tree construction: O(n log n) time, O(n) space.
# Printing codes adds work proportional to total code lengths.
