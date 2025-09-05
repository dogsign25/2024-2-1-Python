start, end = 2, 3
print(f"{start}단부터 {end}단까지의 구구단:")

gugu = (f"{i} x {j} = {i * j:<2d}\n" if j == 9 else f"{i} x {j} = {i * j:<2d} " 
        for i in range(start, end + 1) for j in range(1, 10))

for s in gugu:
    print(s, end='')
