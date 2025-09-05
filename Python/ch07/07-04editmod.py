menu = ['Copy', 'Paste']

def copy():
    print(f'개발 중: {menu[0]}')

def paste():
    print(f'개발 중: {menu[1]}')

if __name__ == '__main__':
    print(f'Edit 메뉴: {menu}')
    copy()
    paste()