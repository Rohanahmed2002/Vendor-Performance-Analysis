import pandas as pd
import os
from sqlalchemy import create_engine
import time

import logging
logging.basicConfig(
    filename='logs/ingestion_db.log',
    level = logging.DEBUG,
    format= "%(asctime)s - %(levelname)s - %(message)s",
    filemode="a" #filemode = append
)

engine = create_engine('sqlite:///inventory.db')

def update_db(df, table_name, conn):
    df.to_sql(table_name, conn, if_exists='replace', index=False)


# def update_db(df, table_name, engine):
#     df.to_sql(table_name, con = engine, if_exists = 'replace', index = False)

'''This function will load CSVs as dataframe and ingest them into db'''
def load_raw_data():
    for file in os.listdir('data'):
                        if '.csv' in file:
                            df = pd.read_csv('data/' + file)
                            logging.info(f'Ingesting {file} in db')
                            update_db(df, file[:-4], engine)
    end = time.time()
    total_time = (end - start)/60
    logging.info("Ingestion Complete")
    logging.info(f'Total time taken = {total_time} minutes')


if __name__ =="__main__":
    load_raw_data()