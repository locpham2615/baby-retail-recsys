# Cập nhật paths trỏ thẳng vào raw
from pathlib import Path
import sys
PROJECT_ROOT = Path().resolve().parent
sys.path.append(str(PROJECT_ROOT))

from config.paths import DATA_DIR
DATA_DIR = Path(str(DATA_DIR))

# Raw paths
USER_GLOB        = str(DATA_DIR / "sales_pers.user_chunk_*.parquet")
ITEM_GLOB        = str(DATA_DIR / "sales_pers.item_chunk_*.parquet")
PURCHASE_GLOB    = str(DATA_DIR / "sales_pers.purchase_history_daily_chunk_*.parquet")
PKL_2025_PARQUET = str(DATA_DIR / "transactions_2025_jan.parquet")

# Output paths
FEAT_DIR         = PROJECT_ROOT / "data" / "processed" / "features"
USER_FEAT_OUT    = str(FEAT_DIR / "user_features.parquet")
ITEM_FEAT_OUT    = str(FEAT_DIR / "item_features.parquet")
INTERACTION_OUT  = str(FEAT_DIR / "interaction_matrix.parquet")
FEAT_DIR.mkdir(parents=True, exist_ok=True)

print("Paths configured:")
print(f"   USER_GLOB     : {USER_GLOB}")
print(f"   ITEM_GLOB     : {ITEM_GLOB}")
print(f"   PURCHASE_GLOB : {PURCHASE_GLOB}")
print(f"   PKL_2025      : {PKL_2025_PARQUET}")
print(f"   FEAT_DIR      : {FEAT_DIR}")