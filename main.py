def MissingNumber(arr, n):
    expected = n * (n+1) // 2
    actual = sum(arr)
    return expected - actual

print(MissingNumber([1,2,3], 4))
