calls = 0

def g(n, p, q):
    global calls
    calls += 1

    if n == 0:
        return p

    if n == 1:
        return q

    return g(n - 1, p, q) + g(n - 2, p, q)

p, q, n = map(int, input().split())

print(g(n, p, q))
print("Calls:", calls)