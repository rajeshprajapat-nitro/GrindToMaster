class Solution(object):
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        count = 0
        coverage = 0
        i = 0

        while i < n:
            coverage += diff[i]

            if coverage > 0:
                i += 1
            else:
                count += 1

                # New bulb covers i-1, i, i+1
                left = i
                right = min(n - 1, i + 2)

                diff[left] += 1
                diff[right + 1] -= 1

                coverage += 1
                i += 1

        return count
