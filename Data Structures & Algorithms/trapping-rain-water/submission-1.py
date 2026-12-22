class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height)-1
        lmax, rmax = height[left], height[right]
        result = 0

        while left < right:
            if lmax < rmax:
                left += 1
                lmax = max(height[left], lmax)
                result += lmax - height[left]

            else:
                right -= 1
                rmax = max(height[right], rmax)
                result += rmax - height[right]


        return result