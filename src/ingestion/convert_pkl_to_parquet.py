"""
convert_pkl_to_parquet.py
Bước duy nhất cần làm trước khi dùng Spark:
Convert 01-2025.pkl → parquet bằng pandas thuần (không cần Spark).

Chạy 1 lần duy nhất, sau đó mọi thứ còn lại dùng Spark bình thường.
"""
import gc
import pickle
import sys
from pathlib import Path
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

sys.path.append(str(Path(__file__).resolve().parent.parent.parent))
from config.paths import PKL_2025_JAN, DATA_DIR

OUTPUT = Path(str(DATA_DIR)) / "transactions_2025_jan.parquet"
CHUNK_SIZE = 500_000

def run():
    print(" Đọc 01-2025.pkl...")
    with open(PKL_2025_JAN, "rb") as f:
        pdf = pickle.load(f)
    print(f"    {len(pdf):,} rows × {len(pdf.columns)} cols")

    # Chuẩn hóa kiểu dữ liệu
    for col in pdf.select_dtypes(include=["datetime64[ns]", "datetimetz"]).columns:
        pdf[col] = pdf[col].astype(str)

    print(f" Ghi ra parquet: {OUTPUT}")
    pdf.to_parquet(OUTPUT, engine="pyarrow", compression="snappy", index=False)

    size_mb = OUTPUT.stat().st_size / 1024**2
    print(f"  Xong! File size: {size_mb:.1f} MB")
    print(f"\n Từ giờ dùng Spark đọc bình thường:")
    print(f"   df_2024 = spark.read.parquet('<folder_2024>/')")
    print(f"   df_2025 = spark.read.parquet('{OUTPUT}')")
    print(f"   df_all  = df_2024.unionByName(df_2025, allowMissingColumns=True)")

if __name__ == "__main__":
    run()