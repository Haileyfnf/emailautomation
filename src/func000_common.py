import os
from settings import ROOT_DIR


class CommonUtil:
    @staticmethod
    def delete_file_in_folder(folder_path):
        """폴더안의 파일 삭제하기"""
        if os.path.exists(folder_path):
            for file in os.scandir(folder_path):
                os.remove(file.path)


if __name__ == '__main__':
    # 파일삭제 테스트 2024.07.29 로이봉
    # folder_path = ROOT_DIR + '/src/excel_template/image/'
    # util = CommonUtil()
    # util.delete_file_in_folder(folder_path)

    pass
