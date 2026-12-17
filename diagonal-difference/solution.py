def diagonalDifference(arr):
    # Subtract mirrored entries before taking one absolute value.
    n = len(arr)
    return abs(sum(row[i]-row[n-1-i] for i,row in enumerate(arr)))

if __name__ == "__main__":
    assert diagonalDifference([[1,2],[4,3]]) == 2
    assert diagonalDifference([[5]]) == 0

