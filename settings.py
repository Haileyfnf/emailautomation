import os
from sqlalchemy import create_engine
from snowflake.sqlalchemy import URL

# 루트폴더 및 디버깅 모드
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_TEMPLATE_FILE_NAME = ROOT_DIR + '/src/excel_template/test_count_sale_report_weekly.xlsm'
TO_EXCEL_FILE_DIR = ROOT_DIR + '/src/excel_template/excel_files'
TO_PDF_FILE_DIR = ROOT_DIR + '/src/excel_template/pdf'
TO_IMAGE_FILE_DIR = ROOT_DIR + '/src/excel_template/image'


def get_snow_dns():
    return {
        "dsn_name": 'snowflake',
        "user": 'roybong',
        "password": '!Fg102938',
    }


def create_snow_engine_with_sqlalchemy():
    user = 'roybong'
    password = '!Fg102938'
    account = 'gv28284.ap-northeast-2.aws'
    database = 'FNF'
    host = "gv28284.ap-northeast-2.aws.snowflakecomputing.com"
    warehouse = 'DEV_WH'
    port = '443'
    role = 'PM_DM'
    schema = 'PRCS'

    engine = create_engine(URL(
        account=account,
        user=user,
        password=password,
        database=database,
        schema=schema,
        warehouse=warehouse,
        role=role,
    ))

    return engine


if __name__ == '__main__':
    pass
