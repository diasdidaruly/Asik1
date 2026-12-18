calls1 = 0
calls2 = 0

def power1(a, n, m):
    global calls1
    calls1 += 1

    if n == 0:
        return 1 % m

    return a * power1(a, n - 1, m) % m

def power2(a, n, m):
    global calls2
    calls2 += 1

    if n == 0:
        return 1 % m

    x = power2(a, n // 2, m)

    if n % 2 == 0:
        return x * x % m

    return x * x * a % m

a, n, m = map(int, input().split())

print(power1(a, n, m))
print("Calls 1:", calls1)

print(power2(a, n, m))
print("Calls 2:", calls2)