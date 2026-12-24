class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = collections.defaultdict(int)
        
        for num in nums:
            counts[num] += 1

        freq_map = [[] for _ in range(len(nums) + 1)] #understand this

        for num, count in counts.items():
            freq_map[count].append(num)
        
        res = []

        for freq in reversed(freq_map):
            if not k:
                continue
            
            for num in freq:
                res.append(num)
                k -= 1
                if freq == k:
                    return res

        return res

        