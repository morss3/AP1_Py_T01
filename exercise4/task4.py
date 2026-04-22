try:
    N = int(input())
except:
    print("Invalid input, N must be int")
else:
    if N < 1:
        print("Invalid input, N must be > 0")
    else:
        prev = [1]
        for i in range(N):
            current = []
            print(*prev)
            current.append(1)
            for j in range(1, len(prev)):
                current.append(prev[j - 1] + prev[j])
            current.append(1)
            prev = current
