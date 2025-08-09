# URL_SERVICE хранит базовый URL веб-сервиса, который используется для доступа к API или другим ресурсам.
# Значение должно быть скопировано из настроек или документации сервиса, к которому предоставляется доступ.
# Пример значения: "https://api.example.com"
URL_SERVICE = "https://7d202c1a-6a48-4a30-913f-307749f97543.serverhub.praktikum-services.ru"

# DOC_PATH содержит путь к документации веб-сервиса.
# Этот путь используется для формирования полного URL пути к документации, добавляя его к базовому URL сервиса.
# В результате получится что-то вроде "https://api.example.com/docs/"
DOC_PATH = "/docs/"

# путь к логам
LOG_MAIN_PATH = "/api/logs/main/"

# получить данные из таблицы пользователей
USERS_TABLE_PATH = "/api/db/resources/user_model.csv"

#создание пользователя
CREATE_USER_PATH = "/api/v1/users/" 

#поиск по набору продуктов
PRODUCTS_KITS_PATH = "/api/v1/products/kits/"
