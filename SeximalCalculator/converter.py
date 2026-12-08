import math


def sign(x):
    return (x > 0) - (x < 0)


def convert(B_10, B=6):
    if B_10 == 0:
        return 0

    A = abs(B_10) - (B_10 % 1)

    f = {1: A}
    x = 2
    while f[x - 1] != 0:
        f[x] = math.floor(f[x - 1] / B)
        x += 1

    a = min(k for k, val in f.items() if val == 0)

    r = {1: (f[1] % B) * (B_10 / abs(B_10))}
    for x_1 in range(2, a + 1):
        r[x_1] = r[x_1 - 1] + ((f[x_1] % B) * (10 ** (x_1 - 1)))

    C_D = abs(B_10) % 1
    k = range(1, 1001)
    D_matches = [val for val in k if abs(val * C_D - round(val * C_D)) < 0.0001]
    D = D_matches[0] if D_matches else 1

    n = range(1, 9)
    n_matches = [val for val in n if ((6 ** val) % D) < 0.0001]
    N = (n_matches + [8])[0]

    L = sum(((math.floor(C_D * (6 ** i))) % 6) / (10 ** i) for i in range(1, N + 1))

    return r[a] + sign(B_10) * L


B_10 = float(input("Enter B_10: "))
print(convert(B_10))
