# B型肝炎健保給付條件檢核 JSON

這個專案整理了台灣 B 型肝炎健保給付條件的結構化資料（JSON 格式），
方便醫護人員、開發者撰寫系統時直接檢核病患是否符合給付。

## 檔案說明
- `conditions.json`  
  以結構化格式整理健保給付條件，包含 ALT、HBV DNA、HBeAg 狀態、孕週數、肝硬化診斷等判斷依據。

- `example_checker.py`  
  範例程式，讀取 JSON 並檢查輸入資料是否符合條件。

## 如何使用
```bash
python example_checker.py
```

## 資料來源
- 健保署「B 型肝炎給付條件」公告（最後更新：2025 年 4 月 1 日）
