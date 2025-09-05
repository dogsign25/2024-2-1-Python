menu = ['Open File...', 'Open Folder...', 'Save']

def open_file():
    print(f'개발 중: {menu[0]}')

def open_folder():
    print(f'개발 중: {menu[1]}')

def save():
    print(f'개발 중: {menu[2]}')    

if __name__ == '__main__':
    print(f'File 메뉴: {menu}')
    open_file()
    open_folder()
    save()
