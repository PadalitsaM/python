try:
    with open('input.txt', 'r', encoding='utf-8') as file:
        n = int(file.readline().strip())
        lines = file.readlines()

    with open('output.txt', 'w', encoding='utf-8') as f:
        if len(lines) == n:
            f.write('YES')
        else:
            f.write('NO')

except ValueError:
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write('ERROR')