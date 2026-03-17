import random

main_site = 'https://stellarburgers.education-services.ru/'

class Credentials:
    email = 'darya_menshchikova_37_126@mail.ru'
    password = '160484'
    name = 'Darya'
    rand_email = f"daria{random.randint(100, 999)}@yy.yu"
    short_password = '123'

timeout = 20  

class Endpoints:
    LOGIN = f"{main_site}login"
    ACCOUNT = f"{main_site}account"
    FEED = f"{main_site}feed"
    MAIN = main_site 