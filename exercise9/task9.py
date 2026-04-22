n, x = input().split()
n = int(n)
x = float(x)

coeffs = []
for i in range(n+1):
    coeffs.append(float(input()))

res = 0.0
for i in range(len(coeffs)):
    a = coeffs[i]
    power = n-i
    if power>0:
        res += a*power*(x**(power-1))

print(f"{res:.3f}")
