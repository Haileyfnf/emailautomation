from snowflake.sqlalchemy import URL
import pandas as pd
from sqlalchemy import create_engine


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
select part_cd, prdt_nm, ord_qty
from prcs.db_prdt
where brd_cd = 'M'
  and sesn = '25S'        
        """
        df = pd.read_sql(sql, engine)
        return df

    def run(self):
        total_ord_qty = 0
        data = self.get_data()
        for i, row in data.iterrows():
            print(row['part_cd'], row['prdt_nm'], row['ord_qty'])
            total_ord_qty += row['ord_qty']
        print(total_ord_qty)


if __name__ == '__main__':
    worker = HateExcelStudy()
    worker.run()