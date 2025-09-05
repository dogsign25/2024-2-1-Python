'''
다음을 참고로 위에서 만든 바이너리 파일 'worldcup.bin'을 새로운 파일 '2018worldcup.bin'에 복사한 후
복사된 파일을 확인하기 위해 파일을 열고 그 내용을 콘솔에 출력하는 프로그램을 작성
-파일 worldcup.bin은 모드 rb로 열어 변수 fromf에 저장
-파일 2018worldcup.bin은 모드 wb로 열어 변수 tof에 저장
-두 개의 파일을 with문 하나로 여는 방법
    with open(...,mode='rb') as fromf, open(...,mode='wb') as tof:
-파일 객체의 함수 read(1) 호출은 1바이트를 익어 반환해 주므로 다음으로 복사가 가능
while True:
    one = fromf.read(1)
    if not one: break
    tof.write(one)
'''
import pickle as pk

with open('worldcup.bin',mode='rb') as fromf, open('2018worldcup.bin',mode='wb') as tof:
    while True:
        one = fromf.read(1)
        if not one : break
        tof.write(one)

with open('2018worldcup.bin',mode='rb') as f:
    wc1 = pk.load(f)
    win1 = pk.load(f)
    print(wc1)
    print(win1)