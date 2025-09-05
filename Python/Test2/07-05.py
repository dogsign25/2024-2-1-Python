'''
다음 내용을 참고해 텍스트에서 가장 빈번하게 등장하는 
단어 10개를 찾아 출력하는 프로그램을 작성하시오
- 모듈 collection의 클래스 Counter를 사용하기 위해 다음 코드 활용
sample_text = Python 3.12 is the latest stable release of the Python programming language, 
    with a mix of changes to the language and the standard library. 
    The library changes focus on cleaning up deprecated APIs, usability, and correctness.
'''

from collections import Counter

def find_most_frequent_words(text, num_words=10):
    # 텍스트를 소문자로 변환하여 대소문자 구분을 제거합니다.
    text = text.lower()
    
    # 단어 단위로 분할합니다.
    words = text.split()

    # 불필요한 구두점을 제거합니다.
    words = [word.strip('.,!?()[]{}-\'"') for word in words]

    # 빈 문자열을 제거합니다.
    words = [word for word in words if word]

    # 단어 빈도수를 계산합니다.
    word_counts = Counter(words)

    # 가장 빈번하게 등장하는 단어를 선택합니다.
    most_common_words = word_counts.most_common(num_words)

    return most_common_words

if __name__ == "__main__":
    sample_text = '''Python 3.12 is the latest stable release of the Python programming language, 
    with a mix of changes to the language and the standard library. 
    The library changes focus on cleaning up deprecated APIs, usability, and correctness.'''

    top_words = find_most_frequent_words(sample_text)
    
    print("가장 빈번하게 등장하는 단어 Top 10:")
    for word, count in top_words:
        print(f"{word}: {count}")