# %% 코딩 예제 02-07-mutablelist.py	가변성과 불변성 객체
# mutable object
os = ['unix', 'mac', 'windows']
print('id(os):', id(os))
os.append('linux')
print('id(os):', id(os))

# immutable object
py ='python'
print('id(py):', id(py))
py ='python' + ' language'
print('id(py):', id(py))
