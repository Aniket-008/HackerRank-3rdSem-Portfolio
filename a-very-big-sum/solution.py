def aVeryBigSum(ar):
    # Use Python integers to preserve sums above the 32-bit limit.
    return sum(ar)

if __name__ == "__main__":
    assert aVeryBigSum([1000000000]*5) == 5000000000
    assert aVeryBigSum([1]) == 1

