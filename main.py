from src.func005_create_excel_files_image import CreateExcelFilesImage
from src.func004_send_email import EmailHandler

if __name__ == '__main__':
    # 엑셀,이미지 처리
    excelWorker = CreateExcelFilesImage()
    excelWorker.run()

    emailWorker = EmailHandler()
    emailWorker.run()
