class Solution(object):
    def deleteGreatestValue(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        biggest = 0
        biggestInEachRow = []
        return_val= 0
        RowLength = len(grid[0])

        for i in grid:
            i.sort()

        return sum(map(max, zip(*grid)))