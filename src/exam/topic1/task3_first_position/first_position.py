n, x = map(int, input().split())
a = list(map(int, input().split()))
left, right = 0, n
while left < right:
    mid = (left + right) // 2
    if a[mid] < x:
        left = mid + 1
    else:
        right = mid
print(left + 1 if left < n and a[left] == x else -1)
