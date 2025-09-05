import random

class RNumber:
    def __init__(self, n):
        self.numbers = sorted(random.sample(range(1,101),n))

    def getnumbers(self):
        return self.numbers

    def __call__(self, count):
        if not (0 <= count <= len(self.numbers)):
            raise Exception("적정한 인자가 아닙니다")
        return sorted(random.sample(self.numbers, count))
    
rd = RNumber(10)
print(rd.getnumbers())
print(rd(8))

print(rd.getnumbers())
print(rd(4))