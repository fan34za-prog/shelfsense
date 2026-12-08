import pandas as pd
import sqlite3
from yolo_detection import YOLODetector
#جدول المنتجات الاساسيه
products = pd.DataFrame([{"product_sku":"Milk-001","product_name":"Milk","min_stock":8,"tar_stock":24},
                         {"product_sku":"Watr-001","product_name":"Watr","min_stock":10,"tar_stock":30},
                         {"product_sku":"Chips-001","product_name":"Chips","min_stock":9,"tar_stock":27},
                         {"product_sku":"Cookies-001","product_name":"Cookies","min_stock":5,"tar_stock":15},
                         {"product_sku":"Juice-001","product_name":"juice","min_stock":10,"tar_stock":30},
                         {"product_sku":"Bread-001","product_name":"Bread","min_stock":6,"tar_stock":18}])

 

conn = sqlite3.connect("shelf.db")
shelf_df = pd.read_sql_query("SELECT product_sku, detected_count FROM detections", conn)
conn.close()

merged_df = pd.merge(products, shelf_df, on="product_sku", how="left")
merged_df["detected_count"] = merged_df["detected_count"].fillna(0).astype(int)
print(merged_df)


# khalid was NOT here
# test comments for github