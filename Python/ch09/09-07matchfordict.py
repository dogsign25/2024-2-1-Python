# %% 코딩 예제 09-07matchfordict.py
taxes = [{'소득세': 25, '설명': '소득에 따른 세금'}, 
       {'부가세': 10, '설명': '부가가치에 대한 세금'}, 
       {'재산세': 8, '설명': '지방세로 재산에 부과되는 세금 ' }]

for tax in taxes:
    match tax:
        case {"소득세": rate, "설명": desc}:
            print(f'{rate}%: {desc}')
        case {"부가세": rate, "설명": desc}:
            print(f'{rate}%: {desc}')
        case {"재산세": rate, "설명": desc}:
            print(f'{rate}%: {desc}')
