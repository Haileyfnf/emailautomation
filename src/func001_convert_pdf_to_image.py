import fitz
from settings import TO_PDF_FILE_DIR, TO_IMAGE_FILE_DIR
import os

"""
Test파일
파일네이밍과 연계해야함
"""


class ConvertImageToPdf:
    def __init__(self):
        self.pdf_folder_name = TO_PDF_FILE_DIR
        self.image_foler_name = TO_IMAGE_FILE_DIR
        self.pdf_file_list = os.listdir(self.pdf_folder_name)

    def convert_image_to_pdf(self):

        for file in self.pdf_file_list:
            root_name = self.pdf_folder_name + "/" + file
            new_image_filename = self.image_foler_name + "/" + file
            doc = fitz.open(root_name)
            for i, page in enumerate(doc):
                img = page.get_pixmap()
                img.save(new_image_filename.replace(".pdf", ".png"))


if __name__ == '__main__':
    myworker = ConvertImageToPdf()
    myworker.convert_image_to_pdf()
