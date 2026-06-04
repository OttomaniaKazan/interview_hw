import configparser
import os
import re

def get_email():
    """ Узнаем почту пользователя """

    while True:
        email = input('Введите вашу почту на gmail.com: ')
        pattern = r"^^[a-zA-Z0-9._%+-]+@gmail\.com$"
        if re.match(pattern, email):
            break
        else:
            print('Неправильный формат почты. Введите корректный email')
    return email

def get_email_password():
    """ Узнаем пароль от почты пользователя """

    while True:
        password = input('Введите пароль от почты: ')
        if password:
            break
        else:
            print('Пароль не может быть пустым. Попробуйте еще раз')
    return password

def set_user_config(email: str|None =None, password: str|None=None):
    """ Сохраняем почту и пароль в файл конфигурации """

    config = configparser.ConfigParser()

    if os.path.exists('config.ini'):
        config.read('config.ini', encoding='utf-8')

    if 'USERS_DATA' not in config:
        config['USERS_DATA'] = {}

    changed = False

    if email is not None and config['USERS_DATA'].get('email') != email:
        config['USERS_DATA']['email'] = email
        changed = True

    if password is not None and config['USERS_DATA'].get('password') != password:
        config['USERS_DATA']['password'] = password
        changed = True

    if changed: 
        with open('config.ini', 'w', encoding='utf-8') as f:
            config.write(f)
        print('Конфигурация обновлена')
    else:
        print('Данные не были изменены')