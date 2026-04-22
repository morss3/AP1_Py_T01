a = int(input())
flag = False
if a>=0:
    copy_a = a
    revers_a = 0
    while copy_a>0:
        digit = copy_a%10
        copy_a = copy_a//10
        revers_a = revers_a*10 +  digit
    if revers_a == a: flag=True
print(flag)