# seisanDx — CSV自動生成ツール

`src/config/data.json` のテンプレートを元に、2025-10-31 時点の構成で
一定間隔ごとに CSV を `output/` へ自動生成します。古いファイルは保持日数を過ぎると削除され、
カウンタが 0000 にリセットされます。

## 使い方

```bash
cd src
python main.py
```
- 生成間隔は `src/config/settings.json` の `interval_seconds`。
- 保持日数は `file_retention_days`。
- ログは `src/logs/app.log`。CSV の文字コードは Shift_JIS 互換の `cp932`。

## 構成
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
