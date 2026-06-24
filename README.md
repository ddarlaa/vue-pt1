# ElectroLibrary

Прототип приложения электронной библиотеки с клиентской частью на Vue 3 и серверной частью на FastAPI.

Проект подготовлен для задания по созданию frontend-составляющей и прототипа структуры приложения: каталог книг, поиск, просмотр карточки книги, добавление новой книги, клиентская маршрутизация и backend API с GET/POST роутами.

## Репозиторий

[https://github.com/ddarlaa/vue-pt1](https://github.com/ddarlaa/vue-pt1)

## Возможности

- просмотр стартового каталога книг;
- поиск книг по каталогу;
- открытие страницы с подробной информацией о книге;
- добавление новой книги через форму;
- клиентская маршрутизация на Vue Router;
- взаимодействие frontend с backend через REST API;
- fallback на локальные моковые данные в браузере, если backend не запущен;
- production-сборка frontend через Vite;
- контейнеризация frontend и backend через Docker Compose.

## Технологии

| Часть | Стек |
| --- | --- |
| Frontend | Vue 3, Vite, Vue Router, Axios |
| Backend | Python, FastAPI, Pydantic, Uvicorn |
| DevOps | Docker, Docker Compose, Nginx |
| Данные | Моковые данные книг, localStorage fallback |

## Структура проекта

```text
.
├── backend/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── docs/
│   └── imgs/
│       └── app.png
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── api/
│       │   └── index.js
│       ├── components/
│       │   └── BookCard.vue
│       ├── router/
│       │   └── index.js
│       ├── views/
│       │   ├── Home.vue
│       │   ├── Books.vue
│       │   ├── BookDetail.vue
│       │   ├── BookNew.vue
│       │   ├── About.vue
│       │   └── NotFound.vue
│       ├── App.vue
│       ├── main.js
│       └── style.css
├── docker-compose.yml
├── package.json
└── README.md
```

## Скриншот приложения

<img width="1919" height="973" alt="Скриншот ElectroLibrary" src="https://github.com/user-attachments/assets/287f8d46-a685-4966-a883-ee44c47b4531" />

## Запуск frontend

Команды можно выполнять из корня проекта.

```bash
npm install --prefix frontend
npm run dev
```

После запуска Vite откроет приложение по адресу:

```text
http://localhost:5173
```

Сборка frontend:

```bash
npm run build
```

Предпросмотр production-сборки:

```bash
npm run preview
```

## Запуск backend

Перейти в папку backend:

```bash
cd backend
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Запустить сервер:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Backend будет доступен по адресу:

```text
http://localhost:8000
```

Документация FastAPI:

```text
http://localhost:8000/docs
```

## Запуск через Docker Compose

Для запуска frontend и backend в контейнерах:

```bash
docker compose up --build
```

После запуска:

| Сервис | Адрес |
| --- | --- |
| Frontend | `http://localhost` |
| Backend | `http://localhost:8000` |
| Swagger UI | `http://localhost:8000/docs` |

Остановка контейнеров:

```bash
docker compose down
```

## API backend

| Метод | Роут | Описание |
| --- | --- | --- |
| GET | `/api/health` | Проверка работы сервера |
| GET | `/api/books` | Получить список книг |
| GET | `/api/books/{book_id}` | Получить книгу по ID |
| POST | `/api/books` | Создать новую книгу |

Пример тела POST-запроса:

```json
{
  "title": "Новая книга",
  "author": "Имя автора",
  "description": "Краткое описание книги",
  "publisher": "Издательство",
  "pages": 320
}
```

## Клиентские маршруты

| Маршрут | Страница |
| --- | --- |
| `/` | Главная страница |
| `/books` | Каталог книг |
| `/books/new` | Добавление книги |
| `/books/:id` | Детальная страница книги |
| `/about` | Об авторе |
| `/:pathMatch(.*)*` | Страница 404 |

## Данные

В приложении используются моковые данные книг. Backend хранит стартовый набор книг в `backend/main.py`.

На клиентской стороне также реализован резервный режим: если FastAPI-сервер не запущен, frontend берет стартовые книги из локального хранилища браузера и позволяет добавлять новые записи через `localStorage`. Это помогает показать работу интерфейса даже без запущенного backend.

## Проверка сборки

Для проверки production-сборки выполните:

```bash
npm run build
```

Ожидаемый результат: Vite создает папку `frontend/dist` без ошибок.

## Статус выполнения задания

- Vite-проект создан.
- Frontend настроен и собирается через `npm run build`.
- Dockerfile и nginx-конфигурация для frontend добавлены.
- Backend на FastAPI реализован.
- Добавлены GET и POST API-роуты.
- Используются моковые данные книг.
- Реализованы основные views для электронной библиотеки.
- Реализован компонент карточки книги `BookCard`.
- Добавлен поиск по книгам в каталоге.
- Реализован клиентский роутер, включая страницу `Об авторе`.
- Frontend связан с backend через Axios.
- Подготовлена структура проекта для отчета и демонстрации.
