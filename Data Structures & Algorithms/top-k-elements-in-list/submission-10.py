class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Approach 1: Bucket Sort
        # count = {}
        # for n in nums:
        #     count[n] = count.get(n, 0) + 1

        # freq = [[] for i in range(len(nums) + 1)]
        # for n, c in count.items():
        #     freq[c].append(n)
        
        # res = []
        # for i in range(len(freq)-1, 0, -1):
        #     for n in freq[i]:
        #         res.append(n)
        #         if len(res) == k:
        #             return res

        # Approach 2: Sorting
        # count = {}
        # for n in nums:
        #     count[n] = count.get(n, 0) + 1
        
        # cnt_val_list = []
        # for num, cnt in count.items():
        #     cnt_val_list.append([cnt, num])
        # cnt_val_list.sort() # sort in place, do not return anyting. sort by the first element

        # res = []
        # while len(res) < k:
        #     res.append(cnt_val_list.pop()[1])
        # return res

        # Approach 3: Min-Heap
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        heap = []
        for num in count.keys():
            heapq.heappush(heap, (count[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res


        

        
    
