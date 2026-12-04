try:
    with open('input.txt', 'r', encoding='utf-8') as file:
        a = int(file.readline())
        b = int(file.readline())
        c = int(file.readline())
    result = a / b + c

    with open('output.txt', 'w',encoding='utf-8') as f:
            f.write(str(result))


except ValueError:
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write('data error')

except ZeroDivisionError:
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write('division by 0')