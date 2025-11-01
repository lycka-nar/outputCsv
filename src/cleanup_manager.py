import os
import logging
from datetime import datetime, timedelta

class CleanupManager:
    def __init__(self, output_dir, retention_days, counter_file="counter.txt"):
        self.output_dir = output_dir
        self.retention_days = retention_days
        self.counter_file = counter_file

    def cleanup_old_files(self):
        try:
            now = datetime.now()
            cutoff = now - timedelta(days=self.retention_days)
            deleted_count = 0

            if not os.path.exists(self.output_dir):
                return

            for filename in os.listdir(self.output_dir):
                if filename.lower().endswith(".csv"):
                    filepath = os.path.join(self.output_dir, filename)
                    file_mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                    if file_mtime < cutoff:
                        os.remove(filepath)
                        deleted_count += 1

            if deleted_count > 0:
                logging.info(f"{deleted_count}件の古いCSVファイルを削除しました。")
                self.reset_counter()

        except Exception as e:
            logging.error(f"ファイル削除中にエラー: {e}")

    def reset_counter(self):
        try:
            with open(self.counter_file, "w") as f:
                f.write("0")
            logging.info("カウンタを0000にリセットしました。")
        except Exception as e:
            logging.error(f"カウンタリセット失敗: {e}")
