f= open("pyzen.txt", mode = "r")
while True:
    line = f.readline()
    if not line: break
    print(line, end="")
f.close()

f= open("pyzen.txt", mode = "r")
for line in f.readlines():
    print(line, end="")
f.close()

f= open("pyzen.txt", mode = "r")
for line in f:
    print(line, end="")
f.close()

