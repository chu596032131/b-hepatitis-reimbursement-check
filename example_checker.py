import json

# 載入條件檔
with open("conditions.json", "r", encoding="utf-8") as f:
    conditions = json.load(f)

# 假設病患資料
patient_data = {
    "HBsAg": True,
    "HBeAg": "negative",
    "ALT倍數": 3,
    "HBV_DNA_IU_mL": 5000,
    "孕週": None,
    "肝硬化": False
}

# 簡單檢核範例
for category in conditions["B肝健保給付條件"]:
    for cond in category["條件"]:
        if cond.get("HBeAg陰性") and patient_data["HBeAg"] == "negative":
            if patient_data["ALT倍數"] >= 2 and patient_data["HBV_DNA_IU_mL"] >= 2000:
                print(f"符合條件：{category['分類']}")
