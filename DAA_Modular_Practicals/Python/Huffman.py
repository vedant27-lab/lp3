import heapq

class Node:
    def __init__(self, ch, freq, left=None, right=None):
        self.ch = ch
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def build_tree(chars, freqs):
    heap = []
    for ch, freq in zip(chars, freqs):
        heapq.heappush(heap, Node(ch, freq))
    # Combine the two smallest nodes until one root remains
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        parent = Node(None, left.freq + right.freq, left, right)
        heapq.heappush(heap, parent)
    return heap[0]


def print_codes(node, code=""):
    if node.left is None and node.right is None:
        print(node.ch, code or "0")
        return
    print_codes(node.left, code + "0")
    print_codes(node.right, code + "1")


def main():
    root = build_tree("ABCD", [5, 9, 12, 13])
    print_codes(root)

main()

# THEORY
# Huffman: greedy lossless prefix coding. Merge the two lowest frequencies repeatedly. Left edge 0, right edge 1. Tree construction O(n log n), space O(n); printing/storing codes adds total code length.
