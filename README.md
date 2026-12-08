
# my-fastapi-project

Учебный проект, в котором разработаны два микросервиса на FastAPI.

## ToDo Service

Сервис для работы с задачами:
- добавление задач;
- просмотр всех задач и отдельной задачи;
- редактирование задач;
- удаление задач.

## Short URL Service

Сервис для сокращения ссылок:
- создание короткой ссылки;
- переход по короткой ссылке;
- просмотр информации о ссылке;
- подсчет количества переходов.

## Запуск

Каждый сервис запускается отдельно.

ToDo Service:

cd todo_app
pip install -r requirements.txt
uvicorn main:app --reload --port 8000


Short URL Service:

cd shorturl_app
pip install -r requirements.txt
uvicorn main:app --reload --port 8001


Документация сервисов доступна по адресам:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8001/docs

Для запуска в Docker подготовлены отдельные Dockerfile. 