
# products = {
#     "1": ("TANG", 45000),
#     "2": ("Snikers", 30000),
#     "3": ("USE BOMBA", 5000),
#     "4": ("DVD", 20000),
#     "5": ("BUGATI", 3500),
#     "6": ("KET", 2500),
#     "7": ("MANGO", 1500),
# }

# cart = []
# while True:

#     print("1 — Показать товары")
#     print("2 — Добавить товар в корзину")
#     print("3 — Показать корзину")
#     print("4 — Удалить товар из корзины")
#     print("5 — Сформировать чек и выйти")
#     print("0 — Выход без покупки")

#     choice = input("Выберите действие: ")

#     if choice == "1":
#         print("Доступные товары:")
#         for key, value in products.items():
#             print(f"{key}. {value[0]} — {value[1]} сом")

#     elif choice == "2":
#         product_id = input("Введите номер товара: ")
#         if product_id in products:
#             cart.append(products[product_id])
#             print(f"Товар '{products[product_id][0]}' добавлен в корзину.")
#         else:
#             print("Ошибка: товара с таким номером нет.")

#     elif choice == "3":
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             print("--- Ваша корзина ---")
#             total = 0
#             for item in cart:
#                 print(f"{item[0]} — {item[1]} сом")
#                 total += item[1]
#             print(f"ИТОГО: {total} сом")

#     elif choice == "4":
#         if not cart:
#             print("Корзина пуста")
#         else:
#             print("--- Корзина ---")
#             for i, item in enumerate(cart, start=1):
#                 print(f"{i}. {item[0]} — {item[1]} сом")
#             try:
#                 remove_index = int(input("Введите номер товара: "))
#                 if 1 <= remove_index <= len(cart):
#                     removed = cart.pop(remove_index - 1)
#                     print(f"Товар '{removed[0]}' удалён из корзины.")
#                 else:
#                     print("Ошибка: неправильный номер.")
#             except ValueError:
#                 print("Ошибка: нужно ввести число.")
    
#     elif choice == "5":
#         print("--- ЧЕК ---")
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             total = 0
#             for item in cart:
#                 print(f"{item[0]} — {item[1]} сом")
#                 total += item[1]
#             print(f"ИТОГО К ОПЛАТЕ: {total} сом")
#         break
#     else:
#         print(" Неверный выбор, попробуйте снова.")














# def translate(word, lang="ru"):
#     if lang == "ru":
#         return "Привет"
#     elif lang == "en":
#         return "Hello"
#     elif lang == "kg":
#         return "Салам"
#     else:
#         return "Язык не поддерживается"
       
# print(translate("hi", "en"))   
# print(translate("hi", "kg"))   
# print(translate("hi", "fr")) 






# def isit(num):
#     s = str(num)
#     return s == s[::-1]


# print(isit(1221))  
# print(isinstance(1234))  



# def имя функции():
#     # тело функции


# def hello(name):
#     print("привет", {name})


# hello("alina")

# def plus(a, b):
#     return a + b

# result = plus(1,2)
# print(result)


# def greet(name = "гость"):
#     print(f"привет , {name}")

# greet()
# greet("alina")


#*args - собирает любое колличество аргументов Кортежа

# def total(*numbers):
#     print(numbers)

# total(1,2,3,4,5,5,5)

# def total(*numbers):
#     return sum(numbers)

# print(total(10,20,30))

#**kwargs - собирает любые Именованные аргументы в словарь

# def info(**data):
#     print(data)

# info(name = "Asel", age=20, country = "KG")

# square = lambda x: x * x

# print(square(5))


# def check_password(password):
#     return len(password) >= 8

# user_input = input("Введите пароль :")
# if check_password(user_input):
#     print("пароль надежный")
# else:
#     print("парoль слишком короткий")



# def delivery_cost(*prices):
#     return sum(prices) + 300* 3

# print(delivery_cost(2000, 2000, 75000))


# def create_text(**info):
#     text = "Здравствуйте"
#     if "name" in info:
#         text += f"{info['name']}"
#     else:
#         text += "!"

#     if "city" in info:
#         text += f"мы видим, что вы из города {info['city']}"
    
#     return text

# print(create_text(name="alina", city="bishkek"))
# print(create_text(name="nurdoolot", city="osh"))


# users = [('azamat', 17), ('diana', 20), ('aibek', 19)]

# users_sorted = sorted(users, key= lambda user:user[1])
# print(users_sorted)
