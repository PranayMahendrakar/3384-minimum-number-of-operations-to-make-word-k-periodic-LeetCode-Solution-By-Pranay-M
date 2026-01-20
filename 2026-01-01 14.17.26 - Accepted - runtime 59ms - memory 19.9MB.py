class Solution:
    def minimumOperationsToMakeKPeriodic(self, word: str, k: int) -> int:
        n = len(word)
        chunks = {}
        for i in range(0, n, k):
            chunk = word[i:i+k]
            chunks[chunk] = chunks.get(chunk, 0) + 1
        max_freq = max(chunks.values())
        return n // k - max_freq