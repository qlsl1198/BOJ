n = input()

result = 0
is_first = True
for i in n.split('-'):
    if is_first:
        result = sum(map(int, i.split('+')))
        is_first = False
    else:
        result -= sum(map(int, i.split('+')))

print(result)