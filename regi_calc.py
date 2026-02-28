def calculate_regi():
    print("=== レジ締め・回収額計算ツール (設定固定版) ===")

    # ==========================================
    # --- 設定：ここを自分の運用に合わせて書き換えてください ---
    # ==========================================
    
    # 1. 明日の朝、絶対にレジに残したい【合計金額】（準備金）
    TARGET_RESERVE_TOTAL = 100000  # 例: 33,000円

    # 2. 各金種で最低限残しておきたい【枚数】
    #（これより多ければ残し、少なければ今ある分だけ残します）
    MIN_RESERVE_COUNTS = {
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
    # ==========================================

    units = [10000, 5000, 1000, 500, 100, 50, 10, 5, 1]
    
    # 今レジにある枚数を入力
    print(f"\n[入力] 今レジにある【枚数】を入力してください（目標残高: {TARGET_RESERVE_TOTAL:,}円）：")
    current_counts = {}
    total_in_drawer = 0
    for u in units:
        try:
            val = input(f"  {u:>5}円札・玉の枚数: ").strip()
            count = int(val) if val else 0
        except ValueError:
            count = 0
        current_counts[u] = count
        total_in_drawer += u * count

    print(f"\n現在のレジ内総額: {total_in_drawer:,} 円")

    # --- 計算ロジック ---
    
    # まず最低枚数を確保する（今ある枚数を超えない範囲で）
    final_reserve_counts = {u: min(current_counts[u], MIN_RESERVE_COUNTS[u]) for u in units}
    current_reserve_sum = sum(u * count for u, count in final_reserve_counts.items())

    if current_reserve_sum > TARGET_RESERVE_TOTAL:
        print(f"\n❌ エラー: 最低枚数の合計 ({current_reserve_sum:,}円) が目標金額 ({TARGET_RESERVE_TOTAL:,}円) を超えています。")
        print("設定の MIN_RESERVE_COUNTS を減らすか、TARGET_RESERVE_TOTAL を増やしてください。")
        return

    # 目標金額ぴったりになるまで、大きいお札から順に「余っている枚数」を準備金に回す
    for u in units:
        remaining_needed = TARGET_RESERVE_TOTAL - current_reserve_sum
        if remaining_needed <= 0:
            break
        
        available_extra = current_counts[u] - final_reserve_counts[u]
        num_to_add = min(available_extra, remaining_needed // u)
        
        final_reserve_counts[u] += num_to_add
        current_reserve_sum += u * num_to_add

    # 結果の表示
    print("\n" + "="*45)
    if current_reserve_sum == TARGET_RESERVE_TOTAL:
        print(f"✅ 目標金額 {TARGET_RESERVE_TOTAL:,} 円 ぴったりに調整完了")
    else:
        print(f"⚠️ 目標 {TARGET_RESERVE_TOTAL:,} 円に対し、{current_reserve_sum:,} 円しか確保できませんでした。")
        print(f"   (不足額: {TARGET_RESERVE_TOTAL - current_reserve_sum:,} 円)")

    print("-" * 45)
    print(f"{'金種':<8} | {'レジに残す(枚)':<10} | {'回収する(枚)':<10}")
    print("-" * 45)
    
    total_collect = 0
    for u in units:
        reserve = final_reserve_counts[u]
        collect = current_counts[u] - reserve
        total_collect += u * collect
        print(f"{u:>5}円   | {reserve:>12}枚 | {collect:>12}枚")
        
    print("-" * 45)
    print(f"本日回収（売上）する合計金額: {total_collect:,} 円")
    print("="*45)

if __name__ == "__main__":
    calculate_regi()