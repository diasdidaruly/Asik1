calls = 0

def binary(n, s):
    global calls
    calls += 1

    if n == 0:
        print(s)
        return

    binary(n - 1, s + "0")
    binary(n - 1, s + "1")

n = int(input())

binary(n, "")

print("Calls:", calls)