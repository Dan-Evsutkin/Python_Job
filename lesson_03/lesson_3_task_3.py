from address import Address
from mailing import Mailing

to_addr = Address("123456", "Москва", "Ленинский проспект", "10", "15")
from_addr = Address("654321",
                    "Санкт-Петербург",
                    "Невский проспект",
                    "20",
                    "30")
mail = Mailing(to_addr, from_addr, 250.0, "TRACK123456")

print(
    f"Отправление {mail.track} из "
    f"{mail.from_address.index}, "
    f"{mail.from_address.city}, "
    f"{mail.from_address.street}, "
    f"{mail.from_address.house} - "
    f"{mail.from_address.apartment} "
    f"в {mail.to_address.index}, "
    f"{mail.to_address.city}, "
    f"{mail.to_address.street}, "
    f"{mail.to_address.house} - "
    f"{mail.to_address.apartment}. "
    f"Стоимость {mail.cost} рублей."
)
