s = 'python'

for char in s:
    print(f'{char}: ', end=' ')
    print("*" * (ord(char) - ord("a") + 1))
    # print(f'{"*" * (ord(char) - ord("a") + 1)}')
