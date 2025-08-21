from settings import ROOT_DIR
from shareplum import Site
from shareplum import Office365
from shareplum.site import Version

"""
2024.07.24 로이봉
테스트 잘된다.
"""


class ImportSharepointData:
    def __init__(self):
        self.sharepoint_username = 'hesed0120@fnfcorp.com'  # ms id
        self.sharepoint_password = '!Fg25014120'  # ms pw
        self.sharepoint_teamsite_nm = 'FPRCSPIHQ-CN'  # sharepoint site 이름 (쉐어포인트 웹으로 들어갔을때 Url 확인)
        self.sharepoint_teamsite_nm_file_dir = '999_DATA_UPLOAD/TEST_ROYBONG'  # 폴더
        self.sharepoint_teamsite_nm_file_nm = 'TEST_ROYBONG_FILE.xlsx'  # 파일이름
        self.local_import_dir = ROOT_DIR + '/src/sharepoint_data/'
        self.local_import_file_name = self.local_import_dir + 'shop_mail_address.xlsx'

    def read_filecontent_name(self):
        username = self.sharepoint_username
        password = self.sharepoint_password
        site_nm = self.sharepoint_teamsite_nm
        file_dir = self.sharepoint_teamsite_nm_file_dir
        file_nm = self.sharepoint_teamsite_nm_file_nm

        # sharepoint file 읽기
        authcookie = Office365("https://fnf365.sharepoint.com", username=username, password=password).GetCookies()
        auth_site = Site('https://fnf365.sharepoint.com/sites/{site_nm}'.format(site_nm=site_nm), version=Version.v365,
                         authcookie=authcookie)
        auth_folder = auth_site.Folder('Shared%20Documents/{file_dir}'.format(file_dir=file_dir))
        file_content = auth_folder.get_file(file_nm)
        return file_content

    def save_file_to_local(self):
        import_dir = ROOT_DIR + '/src/sharepoint_data/'
        import_file_name = import_dir + 'shop_mail_address.xlsx'
        file_content = self.read_filecontent_name()

        with open(import_file_name, 'wb') as file:
            file.write(file_content)


if __name__ == '__main__':
    worker = ImportSharepointData()
    worker.save_file_to_local()
