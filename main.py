import heapq
import os
from collections import Counter

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


class HuffmanCoding:

    def __init__(self):
        self.codes = {}
        self.reverse_codes = {}

    def build_frequency(self, text):
        return Counter(text)

    def build_heap(self, freq_dict):
        heap = []

        for char, freq in freq_dict.items():
            heapq.heappush(heap, Node(char, freq))

        return heap

    def build_tree(self, heap):

        while len(heap) > 1:

            left = heapq.heappop(heap)
            right = heapq.heappop(heap)

            merged = Node(None,
                          left.freq + right.freq)

            merged.left = left
            merged.right = right

            heapq.heappush(heap, merged)

        return heapq.heappop(heap)

    def generate_codes(self, root, current_code=""):

        if root is None:
            return

        if root.char is not None:
            self.codes[root.char] = current_code
            self.reverse_codes[current_code] = root.char
            return

        self.generate_codes(root.left,
                            current_code + "0")

        self.generate_codes(root.right,
                            current_code + "1")

    def compress(self, text):

        encoded = ""

        for ch in text:
            encoded += self.codes[ch]

        return encoded

    def decompress(self, encoded):

        current = ""
        decoded = ""

        for bit in encoded:

            current += bit

            if current in self.reverse_codes:
                decoded += self.reverse_codes[current]
                current = ""

        return decoded


def compression_ratio(original, compressed):

    original_bits = len(original) * 8

    compressed_bits = len(compressed)

    ratio = (
        (original_bits - compressed_bits)
        / original_bits
    ) * 100

    return ratio


def main():

    path = input(
        "Enter file path: "
    )

    with open(path,
              "r",
              encoding="utf-8") as file:
        text = file.read()

    huffman = HuffmanCoding()

    freq = huffman.build_frequency(text)

    print("\nFrequency Table")
    print(freq)

    heap = huffman.build_heap(freq)

    root = huffman.build_tree(heap)

    huffman.generate_codes(root)

    print("\nHuffman Codes")

    for k, v in huffman.codes.items():
        print(k, ":", v)

    compressed = huffman.compress(text)

    with open(
        "compressed.txt",
        "w"
    ) as f:
        f.write(compressed)

    decompressed = huffman.decompress(
        compressed
    )

    with open(
        "decompressed.txt",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(decompressed)

    ratio = compression_ratio(
        text,
        compressed
    )

    print(
        f"\nCompression Ratio: {ratio:.2f}%"
    )

    print(
        "\nFiles generated successfully."
    )


if __name__ == "__main__":
    main()