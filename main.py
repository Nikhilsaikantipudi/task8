import pandas as pd
from load import extract_from_mysql,connect_to_mysql,insert_data,load_to_sql
from transfrom import transform_data


#extract from mysql
def main():

    mysql_engine=connect_to_mysql()
    sql_engine=load_to_sql()

    customer_df,orders_df=extract_from_mysql(mysql_engine)
    #transformed_data
    df=transform_data(customer_df,orders_df)
    print (df)
    
    # 4️⃣ Load transformed data back into MySQL
    insert_data(sql_engine,df, 'customer_orders_summary')
    print("Transformed data loaded into MySQL table: customer_orders_summary")


if __name__=="__main__":
    main()
