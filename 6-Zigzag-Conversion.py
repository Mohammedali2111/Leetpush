class Solution:
    def convert(self, s, numRows):
        if numRows == 1 or numRows >= len(s):
            return s
        rows = [""] * numRows
        r, d = 0, 1
        for ch in s:
            rows[r] += ch
            if r == 0:
                d = 1
            elif r == numRows - 1:
                d = -1
            r += d
        return "".join(rows)