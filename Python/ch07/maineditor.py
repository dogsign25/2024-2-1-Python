import filemod as fm
import editmod as em

print('편집기 개발 중')
print()

print(f'File 메뉴: {fm.menu}')
fm.open_file()
fm.open_folder()
fm.save()
print()

print(f'Edit 메뉴: {em.menu}')
em.copy()
em.paste()
print()

print('편집기 main 종료')

