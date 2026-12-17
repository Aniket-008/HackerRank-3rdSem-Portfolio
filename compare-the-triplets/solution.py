def compareTriplets(a, b):
    # Count strict wins for each side and ignore ties.
    return [sum(x>y for x,y in zip(a,b)), sum(x<y for x,y in zip(a,b))]

if __name__ == "__main__":
    assert compareTriplets([1,2,4],[2,2,3]) == [1, 1]
    assert compareTriplets([2]*3,[2]*3) == [0, 0]

