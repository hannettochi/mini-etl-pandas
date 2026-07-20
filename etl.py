import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, filename="./logs/etl.log",filemode="w",
                    format="%(asctime)s %(levelname)s %(message)s")

logging.info("ETL started")

# Orders
logging.info("Loading orders dataset...")

orders = pd.read_csv("./data/olist_orders_dataset.csv")

logging.info(f"Orders loaded: {orders.shape[0]} rows, {orders.shape[1]} columns")
logging.info(f"Orders duplicates: {orders.duplicated().sum()}")
logging.info(f"Missing order_id: {orders['order_id'].isna().sum()}")

print("\nORDERS\nПервые 5 строк:")
print(orders.head())

print("\nРазмер таблицы:")
print(orders.shape)

print("\nНазвания столбцов:")
print(orders.columns)

print("\nКоличество пустых order_id:")
print(orders["order_id"].isna().sum())

print("\nИнформация о таблице:")
orders.info()

print("\nКоличество дубликатов:")
print(orders.duplicated().sum())

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

orders[date_columns] = orders[date_columns].apply(pd.to_datetime)

print("\nТипы данных после преобразования дат:")
print(orders.dtypes)

logging.info("Converted date columns to datetime")

orders = orders.drop_duplicates()

print("\nКоличество пустых order_id после очистки:")
print(orders["order_id"].isna().sum())

logging.info("Orders cleaned")

# Customers
logging.info("Loading customers dataset...")

customers = pd.read_csv("./data/olist_customers_dataset.csv")

logging.info(f"Customers loaded: {customers.shape[0]} rows, {customers.shape[1]} columns")
logging.info(f"Customers duplicates: {customers.duplicated().sum()}")
logging.info(f"Missing values:\n{customers.isnull().sum()}")

print("\nCUSTOMERS\nПервые 5 строк:")
print(customers.head())

print("\nРазмер таблицы:")
print(customers.shape)

print("\nНазвания столбцов:")
print(customers.columns)

print("\nИнформация о таблице:")
customers.info()

print("\nКоличество пропусков:")
print(customers.isnull().sum())

print("\nКоличество дубликатов:")
print(customers.duplicated().sum())

customers["customer_city"] = (
    customers["customer_city"]
    .str.lower()
    .str.strip()
)

print("\nПервые значения customer_city после очистки:")
print(customers["customer_city"].head())

logging.info("Customer cities converted to lowercase and stripped")


# Order Items
logging.info("Loading order_items dataset...")

items = pd.read_csv("./data/olist_order_items_dataset.csv")

logging.info(f"Order items loaded: {items.shape[0]} rows, {items.shape[1]} columns")
logging.info(f"Order items duplicates: {items.duplicated().sum()}")
logging.info(f"Negative prices: {(items['price'] < 0).sum()}")
logging.info(f"Negative freight values: {(items['freight_value'] < 0).sum()}")

print("\nORDER ITEMS\nПервые 5 строк:")
print(items.head())

print("\nРазмер таблицы:")
print(items.shape)

print("\nНазвания столбцов:")
print(items.columns)

print("\nИнформация о таблице:")
items.info()

print("\nКоличество пропусков:")
print(items.isnull().sum())

print("\nКоличество отрицательных цен:")
print((items["price"] < 0).sum())

print("\nКоличество отрицательной стоимости доставки:")
print((items["freight_value"] < 0).sum())

print("\nКоличество дубликатов:")
print(items.duplicated().sum())


# fact_orders
items_grouped = items.groupby("order_id").agg({
    "order_item_id": "count",
    "price": "sum",
    "freight_value": "sum"
}).reset_index()

logging.info("Aggregated order_items")

items_grouped = items_grouped.rename(columns={
    "order_item_id": "items_count",
    "price": "total_order_amount",
    "freight_value": "total_freight"
})

logging.info("Renamed aggregated columns")

print("\nАгрегированная таблица order_items:")
print(items_grouped.head())

fact_orders = pd.merge(
    orders,
    items_grouped,
    how="left",
    on="order_id"
)

logging.info(f"Built fact_orders ({fact_orders.shape[0]} rows)")

print("\nПервые 5 строк fact_orders:")
print(fact_orders.head())

print("\nРазмер fact_orders:")
print(fact_orders.shape)

print("\nИнформация о fact_orders:")
fact_orders.info()


# dim_customers
dim_customers = customers[[
    "customer_id",
    "customer_unique_id",
    "customer_city",
    "customer_state"
]]

logging.info(f"Built dim_customers ({dim_customers.shape[0]} rows)")

print("\nПервые 5 строк dim_customers:")
print(dim_customers.head())


dim_customers.to_csv(
    "./output/dim_customers.csv",
    index=False,
    sep=";"
)

logging.info("Saved dim_customers.csv")

fact_orders.to_csv(
    "./output/fact_orders.csv",
    index=False,
    sep=";"
)

logging.info("Saved fact_orders.csv")

logging.info("ETL finished successfully")