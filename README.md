# CSV Generation Tool — CSV自動生成ツール

Using the template in `src/config/data.json`, the system automatically generates CSV files in the `output/` directory at regular intervals, 
based on the configuration as of 2025-10-31. Files older than a specified retention period are deleted, and the counter is reset to 0000.

`src/config/data.json` のテンプレートを元に、2025-10-31 時点の構成で
一定間隔ごとに CSV を `output/` へ自動生成します。古いファイルは保持日数を過ぎると削除され、
カウンタが 0000 にリセットされます。

## How to use - 使い方

```bash
cd src
python main.py
```
- The generation interval is defined by `interval_seconds` in `src/config/settings.json`.
- The retention period (in days) is specified by `file_retention_days`.
- Logs are stored in `src/logs/app.log`. The character encoding for the CSV files is `cp932` (Shift_JIS compatible).

- 生成間隔は `src/config/settings.json` の `interval_seconds`。
- 保持日数は `file_retention_days`。
- ログは `src/logs/app.log`。CSV の文字コードは Shift_JIS 互換の `cp932`。

## Composition - 構成
```
seisanDx/
├── docs/
├── output/
├── src/
│   ├── config/
│   ├── logs/
│   ├── cleanup_manager.py
│   ├── csv_generator.py
│   └── main.py
└── README.md
```
