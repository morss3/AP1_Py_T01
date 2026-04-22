def read_n_m():
    try:
        n , t = map(int, input().split())
        if n<=1 or t<=0:
            print("Error, n>=2 and t must be > 0")
            return None, None
        return n, t
    except:
        print("Error, input error (n, m)")
        return None, None

def read_machines(n):
    machines = []
    for _ in range(n):
        try:
            year, price, time = map(int, input().split())
            if year<=1700 or price<=0 or time<=0:
                print("Error, price and time must be > 0 and year > 1700")
                return None
            machines.append((year, price, time))
        except:
            print("Error, input error (year, price, time)")
            return None
    return machines

def group_by_year(machines):
    # use dict
    group_by_year = {}
    for year, price, time in machines:
        if year not in group_by_year:
            group_by_year[year] = []
        group_by_year[year].append((price, time))
    return group_by_year

def find_min_price(group_by_year, t):
    min_total_price = None

    for year in group_by_year:
        group = group_by_year[year]
        l = len(group)
        if l==1:
            continue
        for i in range(l):
            for j in range(i+1, l):
                price1, time1 = group[i]
                price2, time2 = group[j]
                if time1+time2 == t:
                    total_price = price1+price2
                    if min_total_price is None or total_price < min_total_price:
                        min_total_price = total_price
    return min_total_price

# main
n, t = read_n_m()
if n is None:
    exit()

machines = read_machines(n)
if machines is None:
    exit()

grouped= group_by_year(machines)

answer = find_min_price(grouped, t)

if answer is None:
    print("Error, no such machine")
else:
    print(answer)