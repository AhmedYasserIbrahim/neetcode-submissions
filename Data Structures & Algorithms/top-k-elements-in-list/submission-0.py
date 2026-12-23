class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for num in nums:
            freq[num]+=1
        top = sorted(freq, key=freq.get, reverse=True)
        out = top[:k]
        return out