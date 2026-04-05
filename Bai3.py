import pandas as pd

df = pd.read_csv("diem_sinhvien.csv")
print("5 dòng đầu:\n", df.head())
print("\n5 dòng cuối:\n", df.tail())
print("\nThông tin dữ liệu:\n", df.info())
print("\nThống kê mô tả:\n", df.describe())
print("\nKích thước dữ liệu:", df.shape)
print("Tên các cột:", df.columns.tolist())