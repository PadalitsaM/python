months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open('input.txt', 'r') as f:
    current_date = f.readline().strip()
    n = int(f.readline())

    day, month = map(int, current_date.split('.'))
    current = sum(months[:month - 1]) + day

    result = []

    for i in range(n):
        number, date = f.readline().split()
        d, m = map(int, date.split('.'))
        storage = sum(months[:m - 1]) + d

        if current - storage > 3:
            result.append(number)

with open('output.txt', 'w') as f:
    for number in result:
        f.write(number + '\n')