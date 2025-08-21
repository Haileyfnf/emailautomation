from snowflake.sqlalchemy import URL
from sqlalchemy import create_engine, text


class HateExcelStudy:
    def __init__(self):
        pass

    def create_snow_engine_with_sqlalchemy(self):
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

    def get_data(self):
        engine = self.create_snow_engine_with_sqlalchemy()

        sql = """
        SELECT PRDT_CD, PRDT_NM, ORD_QTY
        FROM PRCS.DB_PRDT
        WHERE BRD_CD = 'M'
          AND SESN = '25S';        
        """
        try:
            with engine.connect() as connection:
                result = connection.execute(text(sql))
                data = result.fetchall()  # 데이터를 리스트 형태로 가져옴
            return data
        except Exception as e:
            print(f"데이터베이스 쿼리 실행 중 오류 발생: {e}")
            return []

    def run(self):
        total_ord_qty = 0
        data = self.get_data()
        if not data:
            print("조회된 데이터가 없습니다.")
            return

        for row in data:
            print(f"품번: {row.PRDT_CD}, 제품명: {row.PRDT_NM}, 발주 수량: {row.ORD_QTY}개")
            total_ord_qty += row.ORD_QTY

        print(f"\n25S 시즌 MLB 브랜드 전체 발주 수량: {total_ord_qty}개")


if __name__ == '__main__':
    worker = HateExcelStudy()
    worker.run()
