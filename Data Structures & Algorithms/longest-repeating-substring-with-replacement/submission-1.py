class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        top = 0
        freq = defaultdict(int)
        i = 0
        j = 0
        while(i<len(s)):
            while(j<len(s)):
                freq[s[j]] += 1
                if max(freq.values(), default=0) + k >= j-i+1:
                    top = max(top, j-i+1)
                else:
                    freq[s[j]] -= 1
                    break
                j+=1
            freq[s[i]] -= 1
            i+=1
        return top
            