class Solution:
    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])
        lo, hi = 0, n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            r = max(range(m), key=lambda i: mat[i][mid])
            left = mat[r][mid - 1] if mid > 0 else -1
            right = mat[r][mid + 1] if mid < n - 1 else -1
            if mat[r][mid] > left and mat[r][mid] > right:
                return [r, mid]
            if left > mat[r][mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        return [-1, -1]