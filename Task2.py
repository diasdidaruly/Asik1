calls = 0

def find_max(a, n):
    global calls
    calls += 1

    if n == 1:
        return a[0]

    m = find_max(a, n - 1)

    if a[n - 1] > m:
        return a[n - 1]

    return m

n = int(input())
a = list(map(int, input().split()))

print(find_max(a, n))
print("Calls:", calls)