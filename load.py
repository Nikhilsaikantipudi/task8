import pandas as pd
from sqlalchemy import create_engine
import configparser 
from urllib.parse import quote_plus


def connect_to_mysql():
    config = configparser.ConfigParser()
    config.read(r'D:\DOWNLOADS\TEST 2\TEST\config.config')
 
 #giving connection to mysql
    USERNAME = quote_plus(config['mysql']['username'])
    PASSWORD = quote_plus(config['mysql']['password'])
    HOST = config['mysql']['host']
    DATABASE = config['mysql']['database']
    DRIVER = config['mysql']['driver']
 
 #giving the connection string
    connect_str = f"mysql+{DRIVER}://{USERNAME}:{PASSWORD}@{HOST}/{DATABASE}"
    
    return create_engine(connect_str)

def load_to_sql():
     
   config=configparser.ConfigParser()
   config.read(r'D:\DOWNLOADS\TEST 2\TEST\config.config')
   DRIVER =quote_plus(config['ssms']['DRIVER'])
   SERVER =config['ssms']['SERVER']
   DATABASE =config['ssms']['DATABASE']
   UID =quote_plus(config['ssms']['UID'])
   PWD =quote_plus(config['ssms']['PWD'])
   connection_str=f"mssql+pyodbc://{UID}:{PWD}@{SERVER}/{DATABASE}?driver={DRIVER}&Encrypt=no&TrustServerCertificate=yes"
   return create_engine(connection_str)

#extract from mysql
def extract_from_mysql(mysql_engine):
    customer_df = pd.read_sql('select * from customers_data',con=mysql_engine)   # runs SQL on SQL Server
    orders_df=pd.read_sql('select * from transaction_data',con=mysql_engine)
    return customer_df,orders_df


# insert the data in to table
def insert_data(sql_engine,df,table_name):
    df.to_sql(name=table_name, con=sql_engine, if_exists='replace', index=False)
    return f" Data inserted into table: {table_name}"

