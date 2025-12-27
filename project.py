import json
import os
import random

# 데이터 저장 파일명
DATA_FILE = "menu_data.json"

# [핵심 함수 1] 데이터 로드 (OS + JSON 라이브러리 활용)
def load_data():
    # 파일이 존재하는지 확인 (OS 라이브러리)
    if not os.path.exists(DATA_FILE):
        print(">> 데이터 파일이 없어 기본 데이터를 생성합니다.")
        default_data = [
            {"name": "김밥천국", "category": "한식", "price": 7000, "is_spicy": False, "has_soup": True},
            {"name": "홍콩반점", "category": "중식", "price": 9000, "is_spicy": True, "has_soup": True},
            {"name": "맥도날드", "category": "양식", "price": 8000, "is_spicy": False, "has_soup": False},
            {"name": "초밥대장", "category": "일식", "price": 12000, "is_spicy": False, "has_soup": True},
            {"name": "신전떡볶이", "category": "한식", "price": 6000, "is_spicy": True, "has_soup": True}
        ]
        save_data(default_data)
        return default_data
    
    # 파일이 있으면 JSON 로드
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# [핵심 함수 2] 데이터 저장 (JSON 직렬화)
def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# [기능 1] 메뉴 추천 로직 (필터링 + 랜덤)
def recommend_menu(data):
    print("\n--- [ 스마트 메뉴 추천 ] ---")
    
    # 1. 카테고리 필터링
    print("Q1. 어떤 종류를 드시겠습니까? (1.한식 2.중식 3.일식 4.양식 5.전체)")
    cat_map = {"1": "한식", "2": "중식", "3": "일식", "4": "양식"}
    cat_input = input(">>> 입력: ")
    
    candidates = data[:] # 전체 복사
    
    if cat_input in cat_map:
        target_cat = cat_map[cat_input]
        candidates = [d for d in candidates if d["category"] == target_cat]
    
    if not candidates:
        print(f"!! {target_cat} 카테고리에 해당하는 식당이 없습니다.")
        return

    # 2. 가격 필터링
    print("\nQ2. 가격대는 어떠신가요? (1. 1만원 이하 / 2. 상관없음)")
    price_input = input(">>> 입력: ")
    
    if price_input == "1":
        candidates = [d for d in candidates if d["price"] <= 10000]
        
    if not candidates:
        print("!! 조건에 맞는 가격대의 식당이 없습니다.")
        return

    # 3. 세부 취향 필터링 (매운맛)
    print("\nQ3. 매운 음식이 땡기시나요? (1.네 / 2.아니오 / 3.상관없음)")
    spicy_input = input(">>> 입력: ")
    
    if spicy_input == "1":
        candidates = [d for d in candidates if d["is_spicy"] == True]
    elif spicy_input == "2":
        candidates = [d for d in candidates if d["is_spicy"] == False]

    # 최종 결과 출력 (Random 라이브러리)
    if candidates:
        print("\n[검색 중...] 조건 필터링 완료!")
        print("................................................")
        final_choice = random.choice(candidates) # 랜덤 선택
        
        print(f"\n★ 오늘의 추천 메뉴 ★")
        print(f"식당명: [{final_choice['name']}]")
        print(f"종류: {final_choice['category']} / 가격: {final_choice['price']}원")
        print("------------------------------------------------")
    else:
        print("\n!! 모든 조건에 맞는 식당을 찾지 못했습니다.")

# [기능 2] 맛집 추가 (CRUD - Create)
def add_restaurant(data):
    print("\n--- [ 맛집 데이터 추가 ] ---")
    try:
        name = input("1. 식당 이름: ")
        category = input("2. 카테고리 (한식/중식/일식/양식): ")
        price = int(input("3. 가격 (숫자만 입력): "))
        
        is_spicy_input = input("4. 매운 메뉴인가요? (y/n): ").lower()
        is_spicy = True if is_spicy_input == 'y' else False
        
        has_soup_input = input("5. 국물이 있나요? (y/n): ").lower()
        has_soup = True if has_soup_input == 'y' else False
        
        new_data = {
            "name": name, "category": category, "price": price,
            "is_spicy": is_spicy, "has_soup": has_soup
        }
        
        data.append(new_data)
        save_data(data) # 파일에 즉시 저장
        print(f"\n>> [{name}] 정보가 성공적으로 저장되었습니다!")
        
    except ValueError:
        print("\n[오류] 가격은 숫자만 입력해야 합니다!")

# 메인 실행부
def main():
    menu_list = load_data()
    
    while True:
        print("\n================================================")
        print("      [ SMART LUNCH SELECTOR v1.0 ]")
        print("================================================")
        print("1. 메뉴 추천받기")
        print("2. 맛집 추가하기")
        print("3. 종료")
        print("================================================")
        
        choice = input("[입력] 메뉴를 선택하세요 (1-3): ")
        
        if choice == "1":
            recommend_menu(menu_list)
        elif choice == "2":
            add_restaurant(menu_list)
        elif choice == "3":
            print("프로그램을 종료합니다. 맛점하세요!")
            break
        else:
            print("잘못된 입력입니다. 다시 선택해주세요.")

if __name__ == "__main__":
    main()