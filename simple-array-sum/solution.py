def simpleArraySum(ar):
    # Accumulate each element once.
    return sum(ar)

if __name__ == "__main__":
    assert simpleArraySum([1,2,3]) == 6
    assert simpleArraySum([0]) == 0

