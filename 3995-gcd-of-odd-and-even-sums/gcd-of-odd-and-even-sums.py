class Solution(object):
    def gcdOfOddEvenSums(self, n):
        """
        :type n: int
        :rtype: int
        """
        sumOdd, sumEven, x, remainder = n**2, n**2 + n, 1, 1
        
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
