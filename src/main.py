import os
import time
import json
import logging
from csv_generator import CsvGenerator
from cleanup_manager import CleanupManager

# ==== 設定ファイルの読込み ====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "settings.json")
DATA_FILE = os.path.join(BASE_DIR, "config", "data.json")

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    config = json.load(f)

OUTPUT_DIR = os.path.join(os.path.dirname(BASE_DIR), config["output_dir"]) if not os.path.isabs(config["output_dir"]) else config["output_dir"]
UNIT_NAME = config["unit_name"]
INTERVAL_SECONDS = config["interval_seconds"]
FILE_RETENTION_DAYS = config.get("file_retention_days", 7)

# ==== ログ設定 ====
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "app.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# ==== メイン処理 ====
if __name__ == "__main__":
    logging.info("CSV生成スクリプト開始")

    csv_generator = CsvGenerator(output_dir=OUTPUT_DIR, unit_name=UNIT_NAME, data_file=DATA_FILE)
    cleanup_manager = CleanupManager(output_dir=OUTPUT_DIR, retention_days=FILE_RETENTION_DAYS)

    while True:
        csv_generator.generate_csv()
        cleanup_manager.cleanup_old_files()
        time.sleep(INTERVAL_SECONDS)
