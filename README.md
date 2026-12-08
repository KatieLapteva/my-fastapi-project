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

## Запуск локально

Каждый сервис запускается отдельно.

**ToDo Service:**

```bash
cd todo_app
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Short URL Service:**

```bash
cd shorturl_app
pip install -r requirements.txt
uvicorn main:app --reload --port 8001
```

Документация сервисов доступна по адресам:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8001/docs

## Запуск через Docker

Для каждого сервиса подготовлен отдельный Dockerfile.

Сборка образов:

```bash
sudo docker build -t todo-service:1.0 ./todo_app
sudo docker build -t shorturl_service:1.0 ./shorturl_app
```

Запуск контейнеров:

**ToDo Service:**

```bash
sudo docker run -d --name todo-container -p 8000:80 -v todo_data:/app/data todo-service:1.0
```

**Short URL Service:**

```bash
sudo docker run -d --name shorturl-container -p 8001:80 -v shorturl_data:/app/data shorturl_service:1.0
```

Для хранения данных используются Docker volumes `todo_data` и `shorturl_data`. Данные сохраняются при перезапуске контейнеров.

## Docker Hub

Образы опубликованы в Docker Hub:

- [ToDo Service](https://hub.docker.com/r/katielapteva/todo-service)
- [Short URL Service](https://hub.docker.com/r/katielapteva/shorturl-service)
