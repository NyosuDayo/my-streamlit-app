import streamlit as st

st.title("文具情報まとめアプリ")

# 1. SNS最新情報（仮ウィンドウ）
st.subheader("文具メーカー公式SNS 最新情報")
st.info("ここにSNSの最新情報がスクロール表示されます（実装例）")
st.write("（例）@メーカー公式: 新商品発売！ #文具")

# 2. プレスリリース速報
st.subheader("プレスリリース速報")
st.write("・2025/07/18 新商品「○○」発売（メーカーA）")
st.write("・2025/07/15 コラボ文具発表（メーカーB）")

# 3. お気に入りリスト
st.subheader("お気に入り文具リスト")
if "favorites" not in st.session_state:
    st.session_state.favorites = []
url = st.text_input("お気に入り文具のURLを入力")
if st.button("追加") and url:
    st.session_state.favorites.append(url)
for i, fav in enumerate(st.session_state.favorites):
    st.write(f"{i+1}. {fav}")

# 4. 文具イベントカレンダー（仮表示）
st.subheader("文具イベントカレンダー")
st.write("・2025/07/25 文具女子博（東京ビッグサイト）")
st.write("Googleカレンダー連携は今後実装予定")

st.caption("Powered by Streamlit")


streamlit
