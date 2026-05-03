class Stadium:
    def __init__(self, name="", opening_date="", country="", city="", capacity=0):
        self.__name = name
        self.__opening_date = opening_date
        self.__country = country
        self.__city = city
        self.__capacity = capacity

    def input_data(self):
        print("ВВОД ДАННЫХ О СТАДИОНЕ")
        self.__name = input("Название стадиона: ")
        self.__opening_date = input("Дата открытия (ДД.ММ.ГГГГ): ")
        self.__country = input("Страна: ")
        self.__city = input("Город: ")
        self.__capacity = int(input("Вместимость (человек): "))

    def display_data(self):
        print("ИНФОРМАЦИЯ О СТАДИОНЕ")
        print(f"Название стадиона: {self.__name}")
        print(f"Дата открытия: {self.__opening_date}")
        print(f"Страна: {self.__country}")
        print(f"Город: {self.__city}")
        print(f"Вместимость: {self.__capacity:,} человек")

    def get_name(self):
        return self.__name

    def get_opening_date(self):
        return self.__opening_date

    def get_country(self):
        return self.__country

    def get_city(self):
        return self.__city

    def get_capacity(self):
        return self.__capacity

    def set_name(self, name):
        self.__name = name

    def set_opening_date(self, opening_date):
        self.__opening_date = opening_date

    def set_country(self, country):
        self.__country = country

    def set_city(self, city):
        self.__city = city

    def set_capacity(self, capacity):
        self.__capacity = capacity

if __name__ == "__main__":
    my_stadium = Stadium()
    my_stadium.input_data()
    my_stadium.display_data()