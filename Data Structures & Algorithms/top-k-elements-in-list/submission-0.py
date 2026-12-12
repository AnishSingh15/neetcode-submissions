class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sort = {}

        for num in nums:
            sort[num] = sort.get(num, 0) + 1


        sorterd_nums = sorted(sort, key=sort.get, reverse=True)

        return sorterd_nums[:k]

        