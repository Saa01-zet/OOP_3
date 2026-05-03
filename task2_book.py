class Book:
    def __init__(self, title="", year=0, publisher="", genre="", author="", price=0.0):
        self.__title = title
        self.__year = year
        self.__publisher = publisher
        self.__genre = genre
        self.__author = author
        self.__price = price

    def input_data(self):
        print("ВВОД ДАННЫХ О КНИГЕ")
        self.__title = input("Название книги: ")
        self.__year = int(input("Год выпуска: "))
        self.__publisher = input("Издатель: ")
        self.__genre = input("Жанр: ")
        self.__author = input("Автор: ")
        self.__price = float(input("Цена (руб): "))

    def display_data(self):
        print("ИНФОРМАЦИЯ О КНИГЕ")
        print(f"Название книги: {self.__title}")
        print(f"Год выпуска: {self.__year}")
        print(f"Издатель: {self.__publisher}")
        print(f"Жанр: {self.__genre}")
        print(f"Автор: {self.__author}")
        print(f"Цена: {self.__price:,.2f} руб")

    def get_title(self):
        return self.__title

    def get_year(self):
        return self.__year

    def get_publisher(self):
        return self.__publisher

    def get_genre(self):
        return self.__genre

    def get_author(self):
        return self.__author

    def get_price(self):
        return self.__price

    def set_title(self, title):
        self.__title = title

    def set_year(self, year):
        self.__year = year

    def set_publisher(self, publisher):
        self.__publisher = publisher

    def set_genre(self, genre):
        self.__genre = genre

    def set_author(self, author):
        self.__author = author

    def set_price(self, price):
        self.__price = price

if __name__ == "__main__":
    my_book = Book()
    my_book.input_data()
    my_book.display_data()