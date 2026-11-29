import random


def roll_dice():
    namber = [1, 2, 3, 4, 5, 6]
    a = random.choice(namber)
    return a


def flip_coin():
    coin = ["Орел", "Решка"]
    b = random.choice(coin)
    return b


def generate_password():
    password = random.randint(10000000, 99999999)
    return password


def generate_wish():
    wish = ["Гарного дня!", "Успіхів у навчанні!",
            "Нехай сьогодні все вдається!", "Чудового настрою!"]
    wish2 = random.choice(wish)
    return wish2


def generate_joke():
    joke1 = ["— Боїшся стрибати з парашутом?— Так.— Стрибай без нього",
             "— Коханий, що ти читаєш?— Свідоцтво про шлюб.— Навіщо???—"
             " Термін придатності шукаю…"]
    joke2 = random.choice(joke1)
    return joke2


def generate_fact():
    fact = ["Вода кипить при температурі 100 градусів",
            "Вода замерзає при температурі 0 градусів"]
    fact2 = random.choice(fact)
    return fact2


def generate_quote():
    motivation = ["В тебе все вийде",
                  "Так тримати", "Ти сила"]
    motivation2 = random.choice(motivation)
    return motivation2


def predict_future():
    predict = ["Сьогодні буде вдалий день.",
               "На тебе чекає приємний сюрприз.",
               "Скоро дізнаєшся цікаву новину."]
    predict2 = random.choice(predict)
    return predict2


def generate_compliment():
    compliment = ["Ти молодець",
                  "Ти красивий",
                  "Ти дуже розумний"]
    compliment2 = random.choice(compliment)
    return compliment2


def daily_challenge():
    challenge = ["Прочитай 10 сторінок книги.",
                 "Зроби 20 присідань.",
                 "Вивчи 5 нових англійських слів."]
    challenge2 = random.choice(challenge)
    return challenge2
