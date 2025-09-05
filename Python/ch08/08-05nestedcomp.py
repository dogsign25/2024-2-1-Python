# 행과 열을 정해서 규칙성을 갖는 중첩된 리스트를 생성하는 리스트 컴프리헨션 
ROW= 2
COLUMN = 3
a = [[j for j in range(COLUMN)] for i in range(ROW)]
print(a)

ROW= 2
COLUMN = 4
b = [[i + j for j in range(COLUMN)] for i in range(ROW)]
print(b)

ROW= 4
COLUMN = 3
c = [[i*COLUMN + j for j in range(COLUMN)] for i in range(ROW)]
print(c)
