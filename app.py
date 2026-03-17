import streamlit as st

# --- 1. メニューとフッターを隠すCSSの設定 ---
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;} /* 上部のバーも消したい場合はこれ追加 */
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

st.title("🏦 レジ締め・回収額計算ツール")

# # --- 設定（サイドバーで変更できるようにすると便利） ---
# with st.sidebar:
#     st.header("基本設定")
#     target_total = st.number_input("目標準備金 (円)", value=100000, step=1000)
    
#     st.subheader("最低確保枚数")
#     min_counts = {
#         10000: st.number_input("1万 (枚)", value=0),
#         5000: st.number_input("5千 (枚)", value=10),
#         1000: st.number_input("1千 (枚)", value=25),
#         500: st.number_input("500 (枚)", value=25),
#         100: st.number_input("100 (枚)", value=25),
#         50: st.number_input("50 (枚)", value=26),
#         10: st.number_input("10 (枚)", value=25),
#         5: st.number_input("5 (枚)", value=25),
#         1: st.number_input("1 (枚)", value=25),
#     }

# # --- 入力エリア ---
# st.header("今日のレジ内枚数")
# units = [10000, 5000, 1000, 500, 100, 50, 10, 5, 1]
# current_counts = {}

# # 3列に分けて入力フォームを並べる
# cols = st.columns(3)
# for i, u in enumerate(units):
#     with cols[i % 3]:
#         current_counts[u] = st.number_input(f"{u:,}円", min_value=0, value=0, key=f"unit_{u}")

# --- 設定エリア（スマホで見落とさないよう、開閉式にする） ---
with st.expander("⚙️ 基本設定（目標金額・最低枚数）"):
    target_total = st.number_input("目標準備金 (円)", value=100000, step=1000)
    
    st.write("各金種の最低確保枚数")
    # 設定も2列くらいにしておくとスッキリします
    set_cols = st.columns(2)
    min_counts = {}
    units = [10000, 5000, 1000, 500, 100, 50, 10, 5, 1]
    for i, u in enumerate(units):
        with set_cols[i % 2]:
            min_counts[u] = st.number_input(f"{u:,}円の最低枚数", value=25 if u < 1000 else 0, key=f"min_{u}")

st.divider()

# --- 入力エリア ---
st.header("今日のレジ内枚数")
current_counts = {}

# 【重要】スマホで順番を崩さない工夫
# columnsを使わず、1行ずつ並べるか、1行に2つまでにするのが無難です
for u in units:
    current_counts[u] = st.number_input(f"{u:,}円 (枚)", min_value=0, value=0, key=f"unit_{u}")

# --- 計算ロジック（中身はあなたの作ったものと同じ） ---
if st.button("計算実行", type="primary"):
    total_in_drawer = sum(u * count for u, count in current_counts.items())
    
    # 最低枚数確保
    final_reserve_counts = {u: min(current_counts[u], min_counts[u]) for u in units}
    current_reserve_sum = sum(u * count for u, count in final_reserve_counts.items())

    if current_reserve_sum > target_total:
        st.error(f"最低枚数の合計 ({current_reserve_sum:,}円) が目標金額を超えています！")
    else:
        # ぴったり調整
        for u in units:
            remaining = target_total - current_reserve_sum
            if remaining <= 0: break
            extra = current_counts[u] - final_reserve_counts[u]
            add = min(extra, remaining // u)
            final_reserve_counts[u] += add
            current_reserve_sum += u * add

        # --- 結果表示 ---
        st.success(f"調整完了！ 今日の売上（回収額）: **{total_in_drawer - current_reserve_sum:,}円**")
        
        # 表形式で表示
        res_data = []
        for u in units:
            reserve = final_reserve_counts[u]
            collect = current_counts[u] - reserve
            res_data.append({"金種": f"{u:,}円", "レジに残す": f"{reserve}枚", "回収": f"{collect}枚"})
        
        st.table(res_data)