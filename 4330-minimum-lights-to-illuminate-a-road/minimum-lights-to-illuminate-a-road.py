class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        # Difference array to mark existing coverage in O(n) time
        diff = [0] * (n + 1)
        
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
                
        covered = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                covered[i] = True
                
        added_bulbs = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                # Place a new bulb at min(n - 1, i + 1)
                # This illuminates i, i + 1, and i + 2
                added_bulbs += 1
                i += 3
                
        return added_bulbs
