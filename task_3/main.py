from task_3.config import get_email, get_email_password, set_user_config
from task_3.email_work import Email

def main():
    login = get_email()
    password = get_email_password()
    set_user_config(login, password)
    recipients = ['example@gmail.com', 'example@mail.ru']

    email_work = Email(login, password)
    email_work.send_email('Первое письмо', recipients, 'Всем привет коллеги')
    email_work.recieve_mail()

if __name__ == '__main__':
    main()