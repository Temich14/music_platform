# Запуск

```bash
python -m venv venv
```
активировать окружение
```bash
venv\Scripts\activate
```
установить зависимости
```bash
pip install -r requirements.txt
```
применить миграции
```bash
python manage.py migrate
```
создать суперюзера чтобы можно было если что админкой воспользоваться
```bash
python manage.py createsuperuser
```

загрузить данные в бд
```bash
python manage.py loaddata db_data.json
```

запустить сервер
```bash
python manage.py runserver
```