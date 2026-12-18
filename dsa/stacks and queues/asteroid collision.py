class Solution:
    def asteroidCollision(self, asteroids):
        nums = asteroids
        n = len(nums)
        stack = []

        for i in range(0, n):
            if nums[i] > 0:
                stack.append(nums[i])
            else:
                while len(stack) != 0 and stack[-1] > 0 and stack[-1] < abs(nums[i]):
                    stack.pop()

                if len(stack) != 0 and stack[-1] == abs(nums[i]):
                    stack.pop()
                elif len(stack) == 0 or stack[-1] < 0:
                    stack.append(nums[i])

        return stack


# Try it out
sol = Solution()
print(sol.asteroidCollision([5, 10, -5]))      # [5, 10]
print(sol.asteroidCollision([8, -8]))          # []
print(sol.asteroidCollision([10, 2, -5]))      # [10]
print(sol.asteroidCollision([-2, -1, 1, 2]))   # [-2, -1, 1, 2]