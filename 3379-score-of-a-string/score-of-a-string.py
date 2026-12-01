class Solution(object):
    def scoreOfString(self, s):
        """
        :type s: str
        :rtype: int
        """
        sum = 0
        for i in range(len(s) - 1):
            if ord(s[i]) - ord(s[i + 1]) >= 0:
                sum += ord(s[i]) - ord(s[i + 1])
            else:
                sum += ord(s[i + 1]) - ord(s[i])
        return sum