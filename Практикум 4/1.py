with open('input.txt', 'r', encoding='utf-8') as file:
    data = file.read()

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(data.upper())
