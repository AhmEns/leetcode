class Solution(object):
    def gcdOfOddEvenSums(self, n):
        """
        :type n: int
        :rtype: int
        """
        sumOdd, sumEven, x, remainder = 0, 0, 1, 1
        while 0 < n:
            sumOdd += x
            sumEven += x + 1
            x += 2
            n -= 1
        
        if sumOdd < sumEven:
            while remainder > 0:
                remainder = sumEven % sumOdd
                sumEven = sumOdd
                sumOdd = remainder
            return sumEven
        else:
            while remainder > 0:
                remainder = sumOdd % sumEven
                sumOdd = sumEven
                sumEven = remainder
            return sumOdd
