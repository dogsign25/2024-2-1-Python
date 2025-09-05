'''
다음 내용을 참고해 일정을 관리하는 프로그램을 작성하시오
- 함수 organize_travel_schedule(schedulr_dict):인자 schedule_dict는 딕셔너리 자료형으로
    {일자: 일정}으로 하루 일정을 출력
- 타입 힌트와 함수 주석을 활용
'''

def organize_travel_schedule(schedule_dict) -> None:
    print("하루 일정:")
    for date, plans in schedule_dict.items():
        print(f'{date}:{plans}')

def main():
    travel_schedule : dict[str,str] = {}
    while True:
        date = input("일정 날짜를 입력하세요 (yyyy-mm-dd): ")
        if not date:
            break
        
        plans = input("일정을 입력하세요 (콤마로 구분): ").split(',')
        travel_schedule[date] = plans

    organize_travel_schedule(travel_schedule)

if __name__ == "__main__":
    main()
