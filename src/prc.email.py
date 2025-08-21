def send_email(name, email):
    print(f"{name}님에게 {email} 주소로 이메일을 보냈습니다.")

if __name__ == '__main__':
    receivers = [
        {'name': 'Haenee', 'age': 33, 'email': 'haenee@fnfcorp.com'},
        {'name': 'EJ', 'age': 32, 'email': 'chungej@fnfcorp.com'},
        {'name': 'Leo', 'age': 39, 'email': 'leoyun@fnfcorp.com'}
    ]

    total_age = 0
    num_receivers = len(receivers)

    for receiver in receivers:
        send_email(receiver['name'], receiver['email'])
        total_age += receiver['age']

    average_age = total_age / num_receivers

    print(f"수신자들의 나이 합계는 {total_age}세입니다.")
    print(f"수신자들의 평균 나이는 {average_age:.2f}세입니다.")
