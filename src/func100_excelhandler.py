from settings import get_snow_dns
from settings import ROOT_DIR

import xlwings as xw
from datetime import datetime


class ExcelHandler:
    """
    엑셀을 열어
    1. sql을 실행시켜 데이터를 받고 리포트 새로 고침
    2. country 국가별로 pdf로 내보내기
    3. pdf로 내보내기
    엑셀 종료
    """

    def __init__(self, excel_template_name, to_excel_dir, to_pdf_dir, country_list, end_dt):
        """
        변수 세팅
        :param excel_template_name:
        :param to_excel_dir:
        :param to_pdf_dir:
        :param country_list:
        :param end_dt:
        """
        # 초기 변수
        self.excel_file_path = excel_template_name
        self.to_excel_dir = to_excel_dir
        self.to_pdf_dir = to_pdf_dir
        self.country_list = country_list
        self.end_dt = end_dt
        self.is_debug = False
        self.dns = get_snow_dns()

        # excel workbook 개체 생성
        self.app = xw.App(visible=True)
        self.wb = self.app.books.open(self.excel_file_path)

    def __del__(self):
        """
        객체 소멸 시 : excel workbook 객체 kill
        :return:
        """
        self.wb.close()
        self.app.kill()

    def add_sheet_and_send_info(self):
        """
        워크시트 추가하고 기본정보 전달하기 (dsn정보, info (dir3종세트,country_list, end_dt)
        :param wb:
        :return:
        """
        # 시트 생성
        wb = self.wb
        # wb.sheets.add('tmp_dsn')
        # wb.sheets.add('content')
        # wb.sheets.add('info')

        # SQL, 접속정보 전달
        dns_info = self.dns
        wb.sheets['tmp_dsn'].range('A1').value = dns_info['dsn_name']
        wb.sheets['tmp_dsn'].range('A2').value = dns_info['user']
        wb.sheets['tmp_dsn'].range('A3').value = dns_info['password']

        # info 전달
        wb.sheets['info']['B1'].value = self.end_dt
        wb.sheets['info']['c1'].value = self.to_excel_dir
        wb.sheets['info']['c2'].value = self.to_pdf_dir

        # country 전달
        for idx, country in enumerate(self.country_list):
            wb.sheets['content']['A' + str(idx+1)].value = country

        return 1

    def delete_sheet(self):
        """
        시트 삭제
        :param wb:
        :return:
        """
        # wb = self.wb
        # wb.sheets.add('tmp_dsn')
        # wb.sheets['info'].delete()
        return 1

    def run_macro(self):
        """
        macro 1 : run_sql
        macro 2 : excel 다른 이름으로 저장
        macro 3 : pdf 내보내기

        :param wb:
        :return:
        """
        wb = self.wb
        macro1 = wb.macro('run_sql')
        macro1()

        macro2 = wb.macro('filter_report')
        macro2()

        return 1

    def run(self):
        """
        엑셀 열고, 매크로 처리하기
        :return:
        """

        self.add_sheet_and_send_info()
        self.run_macro()
        # self.delete_sheet()


if __name__ == '__main__':
    """
    unit test 20240729 로이봉
    """
    excel_template_name = ROOT_DIR + '/src/excel_template/test_count_sale_report_weekly.xlsm'
    to_excel_dir = ROOT_DIR + '/src/excel_template/excel_files'
    to_pdf_dir = ROOT_DIR + '/src/excel_template/pdf'
    country_list = ['CHN', 'KOR', 'HMD']
    end_dt = '2024-07-29'

    excelworker = ExcelHandler(excel_template_name, to_excel_dir, to_pdf_dir, country_list, end_dt)
    excelworker.run()
