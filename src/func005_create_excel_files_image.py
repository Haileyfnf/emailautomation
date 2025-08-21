from settings import ROOT_DIR, EXCEL_TEMPLATE_FILE_NAME, TO_PDF_FILE_DIR, TO_EXCEL_FILE_DIR, TO_IMAGE_FILE_DIR
from src.func000_common import CommonUtil
from src.func001_convert_pdf_to_image import ConvertImageToPdf
from src.func100_excelhandler import ExcelHandler


class CreateExcelFilesImage:
    """
    엑셀 매크로를 실행시켜, excel파일과 pdf를 생성하고 → image로 전환시키는 클래스
    """

    def __init__(self):
        """
        주요 상수들은 settings에 선언해놓음
        """
        self.country_list = ['CHN', 'KOR', 'HMD']
        self.delete_folder_list = [TO_PDF_FILE_DIR, TO_EXCEL_FILE_DIR, TO_IMAGE_FILE_DIR]
        self.excel_template_file_name = EXCEL_TEMPLATE_FILE_NAME
        pass

    def delete_old_files(self):
        """
        기존 폴더에 있는 파일 삭제
        :return:
        """
        util = CommonUtil()
        folder_list = self.delete_folder_list
        for folder in folder_list:
            util.delete_file_in_folder(folder)

        return 1

    def run_excel_macro(self):
        """
        엑셀 매크로 실행시킬 때, country에 대한 데이터도 함께 전달해야함
        :return:
        """

        excel_handler = ExcelHandler(self.excel_template_file_name, TO_EXCEL_FILE_DIR, TO_PDF_FILE_DIR,
                                     self.country_list, '2024-07-29')

        excel_handler.run()
        print('엑셀 매크로 실행됨')
        return 1

    def create_image_files(self):
        """
        pdf_folder에 있는 파일을 찾아, 일괄적으로 png로 변환하기
        :return:
        """
        print('이미지 파일 생성됨')
        image_worker = ConvertImageToPdf()
        image_worker.convert_image_to_pdf()
        return 1

    def run(self):
        self.delete_old_files()
        self.run_excel_macro()
        self.create_image_files()


if __name__ == '__main__':
    my_worker = CreateExcelFilesImage()
    my_worker.run()
