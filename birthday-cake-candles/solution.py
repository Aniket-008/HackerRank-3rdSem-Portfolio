def birthdayCakeCandles(candles):
    # Find the maximum height and count all ties.
    return candles.count(max(candles))

if __name__ == "__main__":
    assert birthdayCakeCandles([3,2,1,3]) == 2
    assert birthdayCakeCandles([7]) == 1

