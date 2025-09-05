# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% 학습내용 점검(Checks Learning Contents)

# %%
# %%
# %%
# %%


# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% 도전 프로그래밍
 
# %% 1 Challenge Programming ch10-cp01.py
try:
    index = int(input('1에서 5까지 번호를 선택하세요 > '))

    if 0 <= index <= 5:
        print(f"번호 '{index}': 할 일이 완료되었습니다.")
    else:
        print("유효하지 않은 할 일 번호입니다.")

except ValueError:
    print("올바른 숫자를 입력하세요.")

else:
    print('잘 실행되었습니다.')

finally:
    print('예외처리가 잘 되는군요!')

# %% 2 Challenge Programming ch10-cp02.py
def divide(x, y): 
    try: 
        result = x / y 
    except ZeroDivisionError: 
        print("0으로는 나눌 수 없습니다.") 
    else: 
        print("결과:", result) 
  
divide(3.2, 2) 
divide(5.4, 0) 

# %% 3 Challenge Programming ch10-cp03.py
uyear = {1:'freshman', 2:'sophomore', 3:'junior', 4:'senior'}

try:
    year = int(input('대학 몇학년이지요? ')) 
    if not (1<= year <=4): 
        raise Exception('1~4 정수를 입력하세요.')

except Exception as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))
else:
    print('%d학년: %s' % (year, uyear[year]))
finally:
    print('예외처리가 잘 되는군요!')

# %% 4 Challenge Programming ch10-cp04.py
with open('cp.txt', 'w') as f:
    f.write('freshman\n')
    f.write('sophomore\n')
    f.write('junior\n')
    f.write('senior\n')
        
with open('cp.txt') as f:
    for i, line in enumerate(f):
        print('%2d학년 %s' % (i+1, line.strip('\n')))

# %% 5 Challenge Programming ch10-cp05.py
import pickle as pk

wc = {2010: '남아프리카공화국', 2014: '브라질'}
win = ['스페인', '독일']

with open('worldcup.bin', mode='wb') as file:
    pk.dump(wc, file)
    pk.dump(win, file)
    
with open('worldcup.bin', mode='rb') as file:
    wc1 = pk.load(file)
    win1 = pk.load(file)
    wc1[2018] = '러시아'
    win1.append('프랑스')
    print(wc1)
    print(win1)

# %% 6 Challenge Programming ch10-cp06.py
with open('worldcup.bin', mode='rb') as fromf, \
     open('2018worldcup.bin', mode='wb') as tof:
    while True:
        one = fromf.read(1)
        if not one: break
        tof.write(one)    

import pickle as pk
        
with open('2018worldcup.bin', mode='rb') as file:
    wc1 = pk.load(file)
    win1 = pk.load(file)
    print(wc1)
    print(win1)

# %%
import requests

def translate_english_to_korean(text):
    try:
        # 번역 서비스의 API 엔드포인트와 API 키를 설정합니다.
        api_url = "https://translation.googleapis.com/language/translate"
        api_key = "YOUR_API_KEY_HERE"

        # 사용자로부터 입력 받은 영어 문장을 서비스로 보내 번역합니다.
        response = requests.post(api_url, params={"key": api_key, "source": "en", "target": "ko", "q": text})

        # 응답의 JSON 데이터에서 번역된 텍스트를 추출합니다.
        translated_text = response.json()["data"]["translations"][0]["translatedText"]

        return translated_text
    except requests.RequestException as e:
        print("번역 서비스에 연결할 수 없습니다.")
    except KeyError:
        print("번역 결과를 파싱할 수 없습니다.")
    except Exception as e:
        print(f"오류 발생: {e}")

if __name__ == "__main__":
    input_text = input("번역할 영어 문장을 입력하세요: ")

    if input_text:
        translation = translate_english_to_korean(input_text)
        if translation:
            print(f"번역 결과 (한국어): {translation}")

# def main():
    todo_list = []

    while True:
        print("\n할 일 목록:")
        for i, task in enumerate(todo_list, start=1):
            print(f"{i}. {task}")

        print("\n1. 할 일 추가")
        print("2. 할 일 완료")
        print("3. 나가기")

        choice = input("선택하실 작업 번호를 입력하세요: ")

        if choice == "1":
            task = input("할 일을 입력하세요: ")
            todo_list.append(task)
        elif choice == "2":
            try:
                index = int(input("완료할 할 일의 번호를 입력하세요: ")) - 1
                if 0 <= index < len(todo_list):
                    completed_task = todo_list.pop(index)
                    print(f"'{completed_task}' 할 일이 완료되었습니다.")
                else:
                    print("유효하지 않은 할 일 번호입니다.")
            except ValueError:
                print("올바른 숫자를 입력하세요.")
        elif choice == "3":
            break
        else:
            print("올바른 옵션을 선택하세요.")

if __name__ == "__main__":
    main()

