import email
from email.header import decode_header
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import imaplib
import smtplib
from time import sleep


SMTP = "smtp.gmail.com"
IMAP =  "imap.gmail.com"
PORT = 587

class Email:
    """ Класс для работы с email """

    def __init__(self, login: str, password: str) -> None:
        self.login = login
        self.password = password

    def send_email(self, subject: str, recipients: list[str], message: str) -> None:
        """ Рассылка почты """
        smtp_server = SMTP
        port = int(PORT)
        
        msg = MIMEMultipart()
        msg['From'] = self.login
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject

        msg.attach(MIMEText(message, 'plain'))

        server = smtplib.SMTP(smtp_server, port)
        if server:
            for _ in range(5):
                try:
                    server.starttls()
                    server.login(self.login, self.password)
                    server.send_message(msg)
                    print('Сообщения отправлены')
                finally:
                    server.quit()
                break
            else:
                sleep(10)

    def recieve_mail(self):
        """ Получение непрочитанных писем с сервера """
        imap_server = IMAP

        mail = imaplib.IMAP4_SSL(imap_server)
        try:
            mail.login(self.login, self.password)

            mail.select('inbox')
            status, messages = mail.search(None, 'UNSEEN')

            if status == 'OK' and messages and messages[0].strip():
                recived_emails = {}
                email_ids = messages[0].split()
                for email_id in email_ids:
                    status, message_data = mail.fetch(email_id, 'RFC822')

                    if status != 'OK' or not message_data or message_data[0] is None:
                        continue
                    raw_email = message_data[0][1]

                    msg = email.message_from_bytes(raw_email) # type: ignore

                    subject, encoding = decode_header(msg['Subject'])[0]
                    if isinstance(subject, bytes):
                        subject = subject.decode(encoding or 'utf-8')

                    from_, encoding = decode_header(msg['From'])[0]
                    if isinstance(from_, bytes):
                        from_ = from_.decode(encoding or 'utf-8')

                    recived_emails[email_id.decode('utf-8')] = {
                        'from_': from_,
                        'subject': subject,
                        'message': msg
                    }

                return recived_emails
        finally:
            mail.close()
            mail.logout()
        return {}