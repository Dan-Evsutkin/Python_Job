from YouGile_API import YouGileAPI

api = YouGileAPI('https://ru.yougile.com/api-v2')


def test_yougile():
    # авторизация, получение CompanyId и Key
    api.auth()
    # получение проекта по Id
    api.get_project()
    # создание проекта
    api.creat_project('Who')
    # обновление проекта
    api.put_project("Пример проекта")
    # получение списка компаний без токена, status code 401
    api.negative_get_project()
    # создание проекта без title, status code 400
    api.negative_creat_project()
    # обновление сущьности без указания роли, status code 400
    api.negative_put_project('Whao')
    # при надобности получать новый ключ стоит активировать этот метод из за лимита
    api.delite_key()
