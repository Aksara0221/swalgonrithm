class Book:
    def __init__(self, book_id, title, author, year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year


class Node:
    def __init__(self, book):
        self.data = book
        self.next = None


class BookList:
    def __init__(self):
        self.head = None

    # 중복 체크
    def is_duplicate(self, book_id):
        temp = self.head
        while temp:
            if temp.data.book_id == book_id:
                return True
            temp = temp.next
        return False

    # 도서 추가
    def add_book(self, book_id, title, author, year):
        if self.is_duplicate(book_id):
            print("이미 존재하는 책 번호입니다. 추가 실패.")
            return

        new_book = Book(book_id, title, author, year)
        new_node = Node(new_book)

        if not self.head:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

        print(f"'{title}' 도서가 성공적으로 추가되었습니다.")

    # 도서 삭제 (책 제목 기준)
    def remove_book(self, title):
        if not self.head:
            print("삭제할 도서가 없습니다.")
            return

        if self.head.data.title == title:
            self.head = self.head.next
            print(f"'{title}' 도서가 삭제되었습니다.")
            return

        prev = self.head
        curr = self.head.next

        while curr and curr.data.title != title:
            prev = curr
            curr = curr.next

        if not curr:
            print(f"'{title}' 도서를 찾을 수 없습니다.")
        else:
            prev.next = curr.next
            print(f"'{title}' 도서가 삭제되었습니다.")

    # 도서 조회 (책 제목 기준)
    def search_book(self, title):
        temp = self.head
        while temp:
            if temp.data.title == title:
                b = temp.data
                print("\n도서 조회 결과")
                print(f"책 번호: {b.book_id}")
                print(f"제목: {b.title}")
                print(f"저자: {b.author}")
                print(f"출판 연도: {b.year}\n")
                return
            temp = temp.next
        print(f"'{title}' 도서를 찾을 수 없습니다.")

    # 전체 도서 목록 출력
    def display_all(self):
        if not self.head:
            print("현재 등록된 도서가 없습니다.")
            return

        temp = self.head
        print("\n전체 도서 목록")
        while temp:
            b = temp.data
            print(f"책 번호: {b.book_id}, 제목: {b.title}, 저자: {b.author}, 출판 연도: {b.year}")
            temp = temp.next
        print()


# 메인 실행 함수 (사용자 메뉴)
def main():
    library = BookList()

    while True:
        print("\n===== 도서 관리 프로그램 =====")
        print("1. 도서 추가")
        print("2. 도서 삭제 (책 제목으로 삭제)")
        print("3. 도서 조회 (책 제목으로 조회)")
        print("4. 전체 도서 목록 출력")
        print("5. 프로그램 종료")

        choice = input("메뉴 선택: ")

        if choice == '1':
            try:
                book_id = int(input("책 번호: "))
                title = input("책 제목: ")
                author = input("저자: ")
                year = int(input("출판 연도: "))
                library.add_book(book_id, title, author, year)
            except ValueError:
                print("입력 형식이 올바르지 않습니다.")
        elif choice == '2':
            title = input("삭제할 도서 제목: ")
            library.remove_book(title)
        elif choice == '3':
            title = input("조회할 도서 제목: ")
            library.search_book(title)
        elif choice == '4':
            library.display_all()
        elif choice == '5':
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 입력입니다. 다시 선택하세요.")


if __name__ == "__main__":
    main()
