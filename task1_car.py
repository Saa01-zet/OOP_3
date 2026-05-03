class Car:
    def __init__(self, model="", year=0, manufacturer="", engine_volume=0.0, color="", price=0.0):
        self.__model = model
        self.__year = year
        self.__manufacturer = manufacturer
        self.__engine_volume = engine_volume
        self.__color = color
        self.__price = price

    def input_data(self):
        print("ВВОД ДАННЫХ ОБ АВТОМОБИЛЕ")
        self.__model = input("Название модели: ")
        self.__year = int(input("Год выпуска: "))
        self.__manufacturer = input("Производитель: ")
        self.__engine_volume = float(input("Объем двигателя (л): "))
        self.__color = input("Цвет машины: ")
        self.__price = float(input("Цена (руб): "))

    def display_data(self):
        print("ИНФОРМАЦИЯ ОБ АВТОМОБИЛЕ")
        print(f"Название модели: {self.__model}")
        print(f"Год выпуска: {self.__year}")
        print(f"Производитель: {self.__manufacturer}")
        print(f"Объем двигателя: {self.__engine_volume} л")
        print(f"Цвет машины: {self.__color}")
        print(f"Цена: {self.__price:,.2f} руб")

    def get_model(self):
        return self.__model

    def get_year(self):
        return self.__year

    def get_manufacturer(self):
        return self.__manufacturer

    def get_engine_volume(self):
        return self.__engine_volume

    def get_color(self):
        return self.__color

    def get_price(self):
        return self.__price

    def set_model(self, model):
        self.__model = model

    def set_year(self, year):
        self.__year = year

    def set_manufacturer(self, manufacturer):
        self.__manufacturer = manufacturer

    def set_engine_volume(self, engine_volume):
        self.__engine_volume = engine_volume

    def set_color(self, color):
        self.__color = color

    def set_price(self, price):
        self.__price = price

if __name__ == "__main__":
    my_car = Car()
    my_car.input_data()
    my_car.display_data()