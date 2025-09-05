# map()에서 각각의 문자열을 함수 list를 적용
ai = ['tensor', 'pytorch', 'yolo']
 
# map() 각각의 문자열을 리스트로 생성하므로 2차원 리스트 생성
print( list(map(list, ai)) )
