class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        window_sum = 0 
        left = 0 
        res = 0 

        for right in range(len(arr)):

            window_sum += arr[right]

            if right - left + 1 == k: 
                if window_sum >= k * threshold: 
                    res += 1

                # 移出左边元素，为下一个窗口做准备 
                window_sum -= arr[left]
                left+=1
        return res   