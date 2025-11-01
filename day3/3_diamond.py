n = 4
for i in range(1, n + 1):
    print(('*' * (2 * i - 1)).center(2 * n - 1))
for i in range(n - 1, 0, -1):
    print(('*' * (2 * i - 1)).center(2 * n - 1))