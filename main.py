# 1
# from abc import ABC, abstractmethod
#
# class Order(ABC):
#     def __init__(self, order_id, price):
#         self.__order_id = order_id
#         self.__price = price
#
#     @property
#     def order_id(self):
#         return self.__order_id
#     @order_id.setter
#     def order_id(self, value):
#         self.__order_id = value
#         return self.__order_id
#     @order_id.deleter
#     def order_id(self):
#         del self.__order_id
#
#
#
#     @property
#     def price(self):
#         return self.__price
#
#     @price.setter
#     def price(self, value):
#         self.__price = value
#         return self.__price
#
#     @price.deleter
#     def price(self):
#         del self.__price
#
#
#
#     @abstractmethod
#     def calculate_total(self):
#         pass
#
#     def get_order_info(self):
#         return f"Order {self.__order_id} - Total: {self.calculate_total():,}"
#
#
#
#
#
#
# class FoodOrder(Order):
#     def __init__(self, order_id, price, service_fee):
#         super().__init__(order_id, price)
#         self.service_fee = service_fee
#
#     def calculate_total(self):
#         return self.price + self.service_fee
#
#
#
# class ElectronicsOrder(Order):
#     def __init__(self, order_id, price, tax):
#         super().__init__(order_id, price)
#         self.tax = tax
#
#     def calculate_total(self):
#         return self.price + self.tax
#
#
#
# orders = [
#     FoodOrder(15, 99000, 30000),
#     ElectronicsOrder(16, 150000, 49000)
# ]
#
# for order in orders:
#     print(order.get_order_info())


# from abc import ABC, abstractmethod
#
#
# class Character(ABC):
#     def __init__(self, name, health):
#         self.__name = name
#         self.__health = health
#
#     @property
#     def name(self):
#         return self.__name
#
#     @property
#     def health(self):
#         return self.__health
#
#
#     @abstractmethod
#     def attack(self):
#         pass
#
#     def get_status(self):
#         return f"{self.__name} has {self.__health} health"
#
#
#
# class Warrior(Character):
#     def attack(self):
#         print(f"Warrior {self.name} attacks with sword!")
#
#
#
# class Mage(Character):
#     def attack(self):
#         print(f"Mage {self.name} casts a spell!")
#
#
#
# class Archer(Character):
#     def attack(self):
#         print(f"Archer {self.name} shoots an arrow!")
#
#
#
# characters = [
#     Warrior("Ali", 95),
#     Mage("Vali", 90),
#     Archer("Hasan", 85)
# ]
#
# for i in characters:
#     i.attack()
