# --- 設定：翌日に残す（釣銭準備金）の枚数 ---
# 必要に応じて枚数を書き換えてください
NEXT_DAY_CASH = {
    10000: 0,
    5000: 10,
    1000: 25,
    500: 25,
    100: 25,
    50: 26,
    10: 25,
    5: 25,
    1: 25
}

def calculate_sales():
    print("--- レジ締め計算アプリ ---")
    
    # 準備金の合計を計算
    reserve_total = sum(unit * count for unit, count in NEXT_DAY_CASH.items())
    
    try:
        # 今日のレジ内総額を入力
        total_in_drawer = int(input("レジ内の合計金額を入力してください（円）: "))
        
        # 売上の計算
        sales = total_in_drawer - reserve_total
        
        print("\n" + "="*30)
        print(f"【結果報告】")
        print(f"レジ内の総額　: {total_in_drawer:,} 円")
        print(f"明日の準備金　: {reserve_total:,} 円")
        print("-" * 30)
        
        if sales >= 0:
            print(f"本日の売上（回収額）: {sales:,} 円")
        else:
            print(f"警告: 準備金より少ないです（不足: {abs(sales):,} 円）")
            
        print("\n【明日に残す枚数内訳】")
        for unit, count in NEXT_DAY_CASH.items():
            if count > 0:
                print(f"{unit:>5}円玉・札: {count}枚")
        print("="*30)

    except ValueError:
        print("数字を正しく入力してください。")

if __name__ == "__main__":
    calculate_sales()