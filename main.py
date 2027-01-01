"""나만의 프롬프트 관리 프로그램"""

# 미리 정해 둔 카테고리 목록
CATEGORIES = ["텍스트 생성", "이미지 생성", "영상 생성", "페르소나", "자동화", "기타"]

# 프롬프트 저장소: 리스트 안에 딕셔너리를 하나씩 담는다.
# 프로그램을 종료하면 추가한 내용은 사라지고 아래 기본 데이터로 돌아간다.
prompts = [
    {
        # 4-3 미션(소셜 미디어 콘텐츠 자동 생성)의 인스타그램 규칙
        "title": "인스타그램 글 작성 규칙",
        "content": """[인스타그램 규칙]
- 첫 줄은 스크롤을 멈추게 하는 짧은 한 문장으로 쓰고, 빈 줄로 나눈다.
- body는 해시태그를 빼고 공백 포함 100~200자로 쓴다.
- 마지막 줄은 댓글을 부르는 질문 하나로 끝낸다.
- 해시태그는 정확히 10개를 hashtags에만 넣는다. body에는 쓰지 않는다.
- 말투: 친한 사람에게 말하듯 "~해요"체. 이모지는 2~3개만 쓴다.""",
        "category": "텍스트 생성",
        "favorite": True,
    },
    {
        # 4-3 미션의 대표 이미지 프롬프트
        "title": "소셜 미디어 대표 이미지",
        "content": """"{주제}"를 주제로 한 소셜 미디어 대표 이미지를 만들어 줘.
- 읽는 사람: {타깃 독자}
- 형식: 정사각형, 따뜻한 색감의 손그림 느낌 일러스트. 작은 화면에서도 무엇을 하는 장면인지 한눈에 보이게 가운데에 큰 주제 하나만 둔다.
- 여백: 인스타그램에서 가장자리가 잘려도 괜찮게 중요한 것은 가운데에 모은다.
- 넣지 말 것: 글자, 숫자, 로고, 상표, 말풍선, 실제 인물과 닮은 얼굴, 유명 캐릭터나 특정 작가의 화풍.""",
        "category": "이미지 생성",
        "favorite": False,
    },
    {
        # 2-1 미션(10초 광고 '하루') 씬2의 영상 프롬프트
        "title": "하루 광고 씬2 깨닫는 표정",
        "content": """"아! 하루!" 대사는 한국말로 생성한다. 문뜩 뭔가를 깨달은 얼굴""",
        "category": "영상 생성",
        "favorite": False,
    },
    {
        # 4-3 미션의 공통 규칙 중 역할 부분
        "title": "한국어 소셜 콘텐츠 작성자",
        "content": """너는 한국어 소셜 미디어 콘텐츠 작성자다.
주제: {주제}
키워드: {키워드}
타깃 독자: {타깃 독자}
글의 방향: {글의 방향}""",
        "category": "페르소나",
        "favorite": False,
    },
    {
        # 3-1 미션(숙소 예약 문의 자동화)의 설계 요청
        "title": "숙소 문의 유형 나누기",
        "content": """구글 폼에 문의 내용에 항목을 세분해줘. 가격문의인지 예약 문의인지 두 개가 구분되어야 할 것 같아. 그냥 해당 날짜 가격 문의만 하는 경우도 있잖아""",
        "category": "자동화",
        "favorite": False,
    },
]


def show_menu():
    """메뉴를 화면에 출력한다."""
    print()
    print("=== 나만의 프롬프트 관리 ===")
    print("1. 프롬프트 추가")
    print("2. 프롬프트 목록")
    print("3. 카테고리별 조회")
    print("4. 프롬프트 검색")
    print("5. 프롬프트 상세 보기")
    print("6. 즐겨찾기 관리")
    print("7. 즐겨찾기 목록")
    print("0. 종료")


def print_prompt_line(number, prompt):
    """프롬프트 한 개를 한 줄로 출력한다."""
    star = " ⭐" if prompt["favorite"] else ""
    print(f"{number}. [{prompt['category']}] {prompt['title']}{star}")


def show_list():
    """저장된 모든 프롬프트를 번호와 함께 출력한다."""
    print()
    print("=== 프롬프트 목록 ===")
    if not prompts:
        print("저장된 프롬프트가 없습니다.")
        return

    for number, prompt in enumerate(prompts, start=1):
        print_prompt_line(number, prompt)
    print()
    print(f"총 {len(prompts)}개의 프롬프트")


def input_required(message):
    """빈 값이 아닌 글자를 입력할 때까지 다시 묻는다."""
    while True:
        text = input(message).strip()
        if text:
            return text
        print("값이 비어 있습니다. 다시 입력해 주세요.")


def to_number(text, last):
    """text가 1부터 last 사이의 번호면 숫자로, 아니면 None으로 돌려준다."""
    if text.isdecimal() and 1 <= int(text) <= last:
        return int(text)
    return None


def select_category():
    """카테고리를 목록에서 고르거나 직접 입력받는다."""
    print()
    print("카테고리 선택:")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}) {category}")
    custom_number = len(CATEGORIES) + 1
    print(f"{custom_number}) 직접 입력")

    while True:
        number = to_number(input_required("선택: "), custom_number)
        if number is None:
            print(f"1부터 {custom_number} 사이의 번호를 입력해 주세요.")
        elif number == custom_number:
            return input_required("새 카테고리 이름: ")
        else:
            return CATEGORIES[number - 1]


def add_prompt():
    """새 프롬프트를 입력받아 리스트에 추가한다."""
    print()
    print("=== 프롬프트 추가 ===")
    title = input_required("제목: ")
    content = input_required("내용: ")
    category = select_category()

    prompts.append({
        "title": title,
        "content": content,
        "category": category,
        "favorite": False,
    })
    print()
    print("프롬프트가 추가되었습니다!")


def get_all_categories():
    """기본 카테고리에 직접 입력한 카테고리를 더해 돌려준다."""
    categories = CATEGORIES.copy()
    for prompt in prompts:
        if prompt["category"] not in categories:
            categories.append(prompt["category"])
    return categories


def show_by_category():
    """고른 카테고리의 프롬프트만 출력한다."""
    print()
    print("=== 카테고리별 조회 ===")
    categories = get_all_categories()
    for number, category in enumerate(categories, start=1):
        print(f"{number}) {category}")

    selected = to_number(input("선택: ").strip(), len(categories))
    if selected is None:
        print("잘못된 번호입니다.")
        return

    category = categories[selected - 1]
    print()
    print(f"[{category}] 카테고리 프롬프트:")
    count = 0
    for number, prompt in enumerate(prompts, start=1):
        if prompt["category"] == category:
            print_prompt_line(number, prompt)
            count += 1

    if count == 0:
        print("이 카테고리에는 프롬프트가 없습니다.")
    else:
        print()
        print(f"총 {count}개의 프롬프트")


def search_prompt():
    """제목 또는 내용에 검색어가 들어 있는 프롬프트를 찾는다."""
    print()
    print("=== 프롬프트 검색 ===")
    keyword = input_required("검색어: ").lower()

    print()
    print("검색 결과:")
    count = 0
    for number, prompt in enumerate(prompts, start=1):
        if keyword in prompt["title"].lower() or keyword in prompt["content"].lower():
            print_prompt_line(number, prompt)
            count += 1

    if count == 0:
        print("검색 결과가 없습니다.")
    else:
        print()
        print(f"{count}개의 프롬프트를 찾았습니다.")


def select_prompt():
    """번호를 입력받아 프롬프트를 돌려준다. 잘못된 번호면 None을 돌려준다."""
    number = to_number(input("프롬프트 번호 입력: ").strip(), len(prompts))
    if number is None:
        print("잘못된 번호입니다. 프롬프트 목록에서 번호를 확인해 주세요.")
        return None
    return prompts[number - 1]


def show_detail():
    """프롬프트 한 개의 전체 내용을 출력한다."""
    print()
    print("=== 프롬프트 상세 보기 ===")
    prompt = select_prompt()
    if prompt is None:
        return

    line = "─" * 28
    print()
    print(line)
    print(f"제목: {prompt['title']}")
    print(f"카테고리: {prompt['category']}")
    print(f"즐겨찾기: {'⭐' if prompt['favorite'] else '없음'}")
    print(line)
    print("내용:")
    print(prompt["content"])
    print(line)


def toggle_favorite():
    """고른 프롬프트의 즐겨찾기를 추가하거나 해제한다."""
    print()
    print("=== 즐겨찾기 관리 ===")
    prompt = select_prompt()
    if prompt is None:
        return

    prompt["favorite"] = not prompt["favorite"]
    if prompt["favorite"]:
        print(f"'{prompt['title']}' 프롬프트를 즐겨찾기에 추가했습니다!")
    else:
        print(f"'{prompt['title']}' 프롬프트를 즐겨찾기에서 해제했습니다.")


def show_favorites():
    """즐겨찾기한 프롬프트만 모아서 출력한다."""
    print()
    print("=== 즐겨찾기 목록 ===")
    count = 0
    for number, prompt in enumerate(prompts, start=1):
        if prompt["favorite"]:
            print_prompt_line(number, prompt)
            count += 1

    if count == 0:
        print("즐겨찾기한 프롬프트가 없습니다.")
    else:
        print()
        print(f"총 {count}개의 즐겨찾기")


def main():
    """메뉴를 반복해서 보여 주고, 고른 기능을 실행한다."""
    while True:
        show_menu()
        choice = input("선택: ").strip()

        if choice == "0":
            print("프로그램을 종료합니다.")
            break
        elif choice == "1":
            add_prompt()
        elif choice == "2":
            show_list()
        elif choice == "3":
            show_by_category()
        elif choice == "4":
            search_prompt()
        elif choice == "5":
            show_detail()
        elif choice == "6":
            toggle_favorite()
        elif choice == "7":
            show_favorites()
        else:
            print("잘못된 번호입니다. 메뉴에 있는 번호를 입력해 주세요.")


if __name__ == "__main__":
    main()
