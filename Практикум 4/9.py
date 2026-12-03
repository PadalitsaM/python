import os

os.makedirs('simple', exist_ok=True)

with open('input.txt', 'r', encoding='utf-8') as file:
    with open(os.path.join('simple', 'output.txt'), 'w', encoding='utf-8') as f:
        number = 1
        for line in file:
            if number % 2 == 0:
                f.write(line)
            number += 1