# main.py
# '두근두근 급식실' 앱
# 메뉴 그림과 이름을 보여주고, 하트 버튼을 누르면 하트 수가 1씩 올라갑니다.

import streamlit as st

# ------------------------------------------------------------
# 1. 페이지 기본 설정 (브라우저 탭 제목, 아이콘)
# ------------------------------------------------------------
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# ------------------------------------------------------------
# 2. 제목과 날짜 보여주기
# ------------------------------------------------------------
st.title("두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")

# ------------------------------------------------------------
# 3. 메뉴 목록과 그림 주소 (딕셔너리)
#    '메뉴 이름': '그림 주소' 형태로 짝지어 저장합니다.
# ------------------------------------------------------------
menu_images = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp",
}

# ------------------------------------------------------------
# 4. 하트 수를 저장할 공간 만들기
#    st.session_state는 버튼을 눌러 화면이 다시 실행되어도
#    값을 기억해 주는 저장 공간입니다.
#    처음 한 번만 모든 메뉴의 하트 수를 0으로 만들어 둡니다.
# ------------------------------------------------------------
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menu_images}


# ------------------------------------------------------------
# 5. 버튼을 눌렀을 때 실행할 함수
#    해당 메뉴의 하트 수를 1 올립니다.
# ------------------------------------------------------------
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1


# ------------------------------------------------------------
# 6. 메뉴를 한 줄씩 보여주기
#    st.columns로 한 줄을 세 칸(그림 / 메뉴 이름 / 버튼)으로 나눕니다.
#    items()는 딕셔너리에서 '이름'과 '그림 주소'를 하나씩 꺼내 줍니다.
# ------------------------------------------------------------
for menu, image_url in menu_images.items():
    col_img, col_name, col_btn = st.columns([1, 2, 1], vertical_alignment="center")

    # 왼쪽 칸: 메뉴 그림
    with col_img:
        st.image(image_url, use_container_width=True)

    # 가운데 칸: 메뉴 이름
    with col_name:
        st.write(f"### {menu}")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 하트 수가 보임)
    with col_btn:
        st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}",          # 버튼마다 다른 이름표(key)가 필요해요
            on_click=add_heart,           # 누르면 add_heart 함수 실행
            args=(menu,),                 # 함수에 메뉴 이름을 전달
        )
