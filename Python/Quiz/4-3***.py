# 4-3 영한 사전과 같이 한글과 영어에 대응되는 튜블 korean과 english를 만든 후 표준 입력으로 한글을 입력받아 영어를 출력하는 프로그램을 작성하시오

korean = ('정렬','튜플','목록','사전')
english = ('sorting','tuple','list','dictionary')

instr = input('찾을 단어 입력 ? ')
if instr in korean:
    print(f'{instr}: {english[korean.index(instr)]}')
else:
    print(f'{instr}: 사전에 없습니다.')