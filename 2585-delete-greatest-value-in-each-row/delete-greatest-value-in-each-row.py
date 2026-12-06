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

        while RowLength > 0:
            for i in grid:
                biggestInEachRow.append(i[0])
                i.remove(i[0])
            return_val += max(biggestInEachRow)
            RowLength -= 1

        return return_val