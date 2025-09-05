'''
파일 cp.txt를 만들어 freshman\n sophomore\n junior\n senior\n 4줄을 출력한 후
다시 파일 cp.txt를 열고 한줄 한줄 읽어 콘솔에 다음과 같이 출력되는 프로그램을 작성하시오
-콘솔에 학년을 출력하기 위해 함수 enumrate()를 사용
'''

with open('cp.txt','w') as file:
    file.write('freshman\n')
    file.write('sophomore\n')
    file.write('junior\n')
    file.write('senior\n')

with open('cp.txt','r') as f:
    for i, line in enumerate(f):
        print('%2d학년 %s' %(i+1, line.strip('\n')))
