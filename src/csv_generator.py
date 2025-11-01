import csv
import os
import json
import logging
from datetime import datetime

class CsvGenerator:
    def __init__(self, output_dir, unit_name, data_file, counter_file="counter.txt", max_count=9999):
        self.output_dir = output_dir
        self.unit_name = unit_name
        self.data_file = data_file
        self.counter_file = counter_file
        self.max_count = max_count

    def load_counter(self):
        if os.path.exists(self.counter_file):
            with open(self.counter_file, "r") as f:
                content = f.read().strip()
                return int(content) if content else 0
        return 0

    def save_counter(self, value):
        with open(self.counter_file, "w") as f:
            f.write(str(value))

    def load_data(self):
        with open(self.data_file, "r", encoding="utf-8") as f:
            return json.load(f)["rows"]

    def generate_csv(self):
        counter = self.load_counter()
        rows = self.load_data()

        filename_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # for filename
        data_timestamp = datetime.now().strftime("%Y/%m/%d %H:%M:%S")  # for replacement

        filename = f"LOG00002_{filename_timestamp}_{counter:04d}.csv"
        filepath = os.path.join(self.output_dir, filename)

        processed_rows = []
        for row in rows:
            processed_row = [str(item).replace("{timestamp}", data_timestamp) for item in row]
            processed_rows.append(processed_row)

        try:
            os.makedirs(self.output_dir, exist_ok=True)
            with open(filepath, "w", newline="", encoding="cp932") as f:
                writer = csv.writer(f)
                writer.writerows(processed_rows)
            logging.info(f"CSVファイル生成成功: {filepath}")
        except Exception as e:
            logging.error(f"CSVファイル生成失敗: {e}")

        counter = (counter + 1) % (self.max_count + 1)
        self.save_counter(counter)
