class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = right_max = total = 0
        l,r = 0 , len(height)-1

        while l <= r:
            if right_max < left_max:
                right_max = max(right_max, height[r])
                total += right_max - height[r]
                r-=1
            else:
                left_max = max(left_max, height[l])
                total += left_max - height[l]
                l+=1
        return total