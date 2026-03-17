import streamlit as st
st.set_page_config(layout="wide")
st.title("🏰 ディズニールート計算アプリ（仮）")
# 1. 地図データ（マップを少し広くしました！）
# エントランスからはシンデレラ城にしか行けない設定です
times = {
    "エントランス": {"シンデレラ城": 5},
    "シンデレラ城": {"エントランス": 5, "スペース・マウンテン": 3, "ビッグサンダー": 4},
    "スペース・マウンテン": {"シンデレラ城": 3},
    "ビッグサンダー": {"シンデレラ城": 4,"スプラッシュ・マウンテン": 3},
    "スプラッシュ・マウンテン": {"ビッグサンダー": 3}
}
attractions = list(times.keys())

wait_times = {
    "エントランス": 0,
    "シンデレラ城": 5,
    "スペース・マウンテン": 60,
    "ビッグサンダー": 45,
    "スプラッシュ・マウンテン": 70
}

# 2. 【最強の脳みそ】最短ルートを計算する関数（ダイクストラ法）
def get_shortest_route(start, goal, graph):
    # 最初は全ての場所までの時間を「無限大（float('inf')）」にしておく
    distances = {node: float('inf') for node in graph}
    distances[start] = 0 # 出発地から出発地は0分
    previous_nodes = {}  # どこから来たかをメモする箱
    unvisited = list(graph.keys()) # まだ行ってない場所リスト

    while unvisited:
        # まだ行ってない場所の中で、今一番「時間が短い」場所を選ぶ
        current = min(unvisited, key=lambda node: distances[node])

        # ゴールに着いたら計算ストップ！
        if current == goal:
            break

        unvisited.remove(current)

        # 今いる場所から行ける「隣の場所」をチェック
        for neighbor, time in graph[current].items():
            new_distance = distances[current] + time # 今までの時間 ＋ 隣までの時間
            
            # もし新しい道の方が早かったら、メモを更新する！
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous_nodes[neighbor] = current # 「ここを通ってきたよ」とメモ

    # ゴールから逆算して、通るべきルートのリストを作る
    path = []
    current = goal
    while current in previous_nodes:
        path.insert(0, current)
        current = previous_nodes[current]
    if path:
        path.insert(0, start)

    return distances[goal], path

# 3. 画面の部品
st.subheader("どこからどこへ行く？")
col1, col2 = st.columns(2)

with col1:
    start = st.selectbox("出発地を選んでね", attractions)
with col2:
    goal = st.selectbox("目的地を選んでね", attractions)

# 4. 検索ボタンと結果の表示
if st.button("ルートを検索！"):
    st.balloons()
    goal_wait = wait_times[goal]
    if start == goal:
        st.warning("同じ場所が選ばれています！")
    else:
        # さっき作った「脳みそ（関数）」にデータを入れて、結果を受け取る
        total_time, route_path = get_shortest_route(start, goal, times)
        
        # 矢印（ ➔ ）でルートを繋げて表示する
        route_str = " ➔ ".join(route_path)
        # 【修正前】 st.success(f"移動に...合計で {total_time + goal_wait} 分かかります！")
        
        # 【修正後】 デカデカと数字を表示する！
        st.metric(label="合計所要時間", value=f"{total_time + goal_wait} 分")
        st.write(f"（内訳：移動 {total_time} 分 ＋ 待ち {goal_wait} 分）")
        st.info(f"通るルート: {route_str}")