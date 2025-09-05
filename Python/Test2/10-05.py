'''
표준 모듈 pickle을 사용하여 다음 내용을 바이너리 파일 worldcup.bin에 저장한 후 
다시 읽어 딕셔너리와 리스트의 내용을 하나씩 추가하고 다음과 같이 콘솔에 출력하는 프로그램을 작성하시오
'''

import pickle as pk

wc = {2010:'남아프리카공화국',2014:'브라질'}
win = ['스페인','독일']

with open('worldcup.bin','wb') as file:
    pk.dump(wc, file)
    pk.dump(win, file)

with open('worldcup.bin','rb') as file:
    wc1 = pk.load(file)
    win1 = pk.load(file)
    wc1[2018]='러시아'
    win1.append('프랑스')
    print(wc1)
    print(win1)

