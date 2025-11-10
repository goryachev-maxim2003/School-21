import sys

def call_center(clients, recipients):
    """Создайте список клиентов, которые ещё не получили ваше рекламное письмо.
Этот список будет отправлен в колл-центр, чтобы связаться с этими людьми."""
    print(clients - recipients)
def potential_clients(participants, clients):
    """Составьте список участников, которые не являются вашими клиентами. 
Вы отправите им вводное электронное письмо о ваших продуктах"""
    print(participants - clients)
def loyalty_program(clients, participants):
    """Составьте список клиентов, которые не участвовали в мероприятии. 
Вы отправите им ссылку на видео и слайды с мероприятия."""
    print(clients - participants)

def f(arg):
    # это адреса электронной почты ваших клиентов
    clients = set(['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
    'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
    'elon@paypal.com', 'jessica@gmail.com'])
    # содержит адреса электронной почты участников вашего последнего мероприятия (некоторые из них были вашими клиентами)
    participants = set(['walter@heisenberg.com', 'vasily@mail.ru',
    'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
    'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com'])
    # содержит адреса электронной почты ваших клиентов, которые просмотрели ваше последнее рекламное письмо
    recipients = set(['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is'])
    if arg == "call_center":
        call_center(clients, recipients)
    elif arg == "potential_clients":
        potential_clients(participants, clients)
    elif arg == "loyalty_program":
        loyalty_program(clients, participants)
    else:
        raise ValueError("полученное значение не является одним из возможных вариантов: call_center, potential_clients, loyalty_program")
if __name__ == "__main__":
    arguments = sys.argv[1:]
    if len(arguments) == 1:
        f(arguments[0])