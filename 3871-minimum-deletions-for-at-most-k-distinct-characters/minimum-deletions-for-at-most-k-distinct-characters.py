class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        from collections import Counter
        counts = sorted(Counter(s).values())

        d = max(0, len(counts) - k)

        return sum(counts[:d])


        