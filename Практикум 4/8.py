with open('input.txt', 'r') as f:
    steps = list(map(int, f.readlines()))

months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if len(steps) == 366:
    months[1] = 29

start = 0

with open('output.txt', 'w') as f:
    for days in months:
        average = sum(steps[start:start + days]) / days
        f.write(str(average) + '\n')
        start += days