with open('input.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

with open('output.txt', 'w', encoding='utf-8') as f:
    for line in lines:
        f.write(line[0])