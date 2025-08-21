class EmailSender:
    def __init__(self, receivers):
        self.receivers = receivers

    def send_email(self, name, email):
        print(f"{name}님에게 {email} 주소로 이메일을 보냈습니다.")

    def send_to_josh(self):
        for receiver in self.receivers:
            if receiver['name'] == 'Josh':
                self.send_email(receiver['name'], receiver['email'])


if __name__ == '__main__':
    receivers = [
        {'name': 'Roy', 'email': 'hesed0120@fnfcorp.com'},
        {'name': 'Josh', 'email': 'kgi083@fnfcorp.com'},
        {'name': 'Rachel', 'email': 'silver@fnfcorp.com'},
        {'name': 'Cow', 'email': 'kbu555@fnfcorp.com'}
    ]

    email_sender = EmailSender(receivers)
    email_sender.send_to_josh()
