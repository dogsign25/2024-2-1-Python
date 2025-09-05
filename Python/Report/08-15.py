def all_even():
    n = 0
    while True:
        yield n
        n += 2
    
evens = all_even()

for _ in range(1000):
    next(evens)

print(next(evens))