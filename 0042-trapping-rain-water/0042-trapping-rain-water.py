class Solution(object):
    def trap(self, height):

        stack = []
        water = 0

        for i in range(len(height)):

            while stack and height[i] > height[stack[-1]]:

                bottom = stack.pop()

                if not stack:
                    break

                left = stack[-1]
                right = i

                width = right - left - 1

                bounded_height = min(height[left], height[right]) - height[bottom]

                water += width * bounded_height

            stack.append(i)

        return water
        