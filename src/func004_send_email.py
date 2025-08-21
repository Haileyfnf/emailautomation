import win32com.client
from PIL import Image
import io
import base64
from settings import ROOT_DIR, TO_IMAGE_FILE_DIR, TO_EXCEL_FILE_DIR
import pandas as pd


class EmailHandler:
    def __init__(self):
        self.email_receiver_list = self.get_reciever()

    def get_reciever(self):
        df = pd.read_excel(ROOT_DIR + '/src/sharepoint_data/email_list.xlsx')
        email_receiver_list = []
        for index, row in df.iterrows():
            account_name = row['account_name']
            email_address = row['email_address']
            country = row['country']
            cc = [row['cc1'], row['cc2'], row['cc3'], row['cc4'], row['cc5'], row['cc6'], row['cc7'], row['cc8'],
                  row['cc9'], row['cc10']]

            cc = [x for x in cc if str(x) != 'nan']

            dataset = {
                'account_name': account_name,
                'email_address': email_address,
                'country': country,
                'cc': cc
            }
            email_receiver_list.append(dataset)

        return email_receiver_list

    def set_content(self):
        """
        Sender, Receiver, Subject, Content, Attachment, Image
        :return: content_data
        """
        content_data = {}
        return content_data

    def get_image_for_attachment(self, shop_id):
        image = ""
        return image

    def send_email(self):
        outlook = win32com.client.Dispatch("Outlook.Application")

        for receiver in self.email_receiver_list:
            send_mail = outlook.CreateItem(0)
            print(receiver['email_address'])
            send_mail.To = receiver['email_address']
            send_mail.CC = ";".join(receiver['cc'])
            send_mail.Subject = f"주간 판매실적 리포트 [{receiver['country']}] 2024-07-29 기준'"  # 메일 제목

            body = f"""
            <h1> Dear {receiver['account_name']} </h1>
            <p> 주간 판매 실적 내용 송부드립니다. </p>
            <p> 곧 소스코드 인계할게요 홧팅 </p>
            """

            excel_file_name = TO_EXCEL_FILE_DIR + "/" + receiver['country'] + '.xlsx'
            send_mail.Attachments.Add(excel_file_name)

            image_name = TO_IMAGE_FILE_DIR + '/' + receiver['country'] + '.png'
            img = Image.open(image_name)

            # 스트림에 이미지 데이터를 저장합니다.
            bytearr = io.BytesIO()
            img.save(bytearr, format="JPEG")

            # 이미지 바이너리를 읽고 base64로 인코딩합니다.
            imgbytearr = bytearr.getvalue()
            encoded_image = base64.b64encode(imgbytearr).decode("utf-8")

            # 이메일에 첨부하기 위해 img 태그에 이미지 데이터를 넣습니다.
            body += f'<img src="data:image/png;base64,{encoded_image}" />'

            send_mail.HTMLBody = body

            send_mail.Save()
            send_mail.Send()

    def run(self):
        self.send_email()
        return 1


if __name__ == '__main__':
    myworker = EmailHandler()
    myworker.run()
