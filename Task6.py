calls = 0
moves = 0

def hanoi(n, a, c, b):
    global calls, moves
    calls += 1

    if n == 0:
        return

    hanoi(n - 1, a, b, c)

    print("Disk", n, ":", a, "->", c)
    moves += 1

    hanoi(n - 1, b, c, a)

n = int(input())

hanoi(n, "A", "C", "B")

print("Moves:", moves)
print("Calls:", calls)