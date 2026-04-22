line = input()
# print(float(line)*2)
if not line:
    print("Empty String")
else:
    sign = 1
    start_idx = 0

    if line[0] == "-":
        sign = -1
        start_idx = 1
    elif line[0] == "+":
        start_idx = 1

    if start_idx == len(line):
        print("Invalid Input")
        exit()

    res = 0.0
    has_dot = False
    frac_part = 10.0

    for i in range(start_idx, len(line)):
        num = line[i]

        if num == ".":
            if has_dot:
                print("Invalid Input, too many dots")
                exit()
            has_dot = True
            continue

        if "0" <= num <= "9":
            digit = ord(num) - ord("0")
            if not has_dot:
                res = res * 10 + digit
            else:
                res += digit / frac_part
                frac_part *= 10
        else:
            print("Invalid Input, not a number")
            exit()

    answer = res * sign * 2
    print(f"{answer:.3f}")
