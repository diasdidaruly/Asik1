calls = 0

def mystery(n):
    global calls
    calls += 1

    if n <= 0:
        return

    print(n, end=" ")
    mystery(n - 2)
    print(n, end=" ")

n = int(input())

mystery(n)
print()
print("Calls:", calls)