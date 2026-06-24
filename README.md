# ElectroLibrary

Прототип SPA-приложения электронной библиотеки с клиентской частью на Vue 3 и серверной частью на Python/FastAPI.

## Титульная часть

| Поле | Значение |
| --- | --- |
| Название работы | Разработка SPA-приложения на Vue 3 с сервером на Python |
| Проект | ElectroLibrary |
| Автор | dpugi |
| Дата | 2026 |
| Репозиторий | [https://github.com/ddarlaa/vue-pt1](https://github.com/ddarlaa/vue-pt1) |

## Цель работы

Освоить основные возможности Vue 3: компоненты, props, события, формы, `v-model`, `computed`, `watch`, жизненный цикл, refs, слоты, Vue Router, а также взаимодействие с REST API, серверную разработку на FastAPI и контейнеризацию приложения через Docker.

## Реализованный функционал

- отображение списка книг;
- поиск по названию, автору, издательству, ISBN и тематике;
- фильтрация по статусу: все, в наличии, выданные, забронированные, избранные;
- сортировка по дате добавления и по алфавиту;
- создание новой книги;
- редактирование книги;
- удаление книги;
- изменение статуса книги;
- добавление книги в избранное;
- бронирование книги;
- подборки книг по тематике;
- детальная страница книги;
- страница “Об авторе”;
- страница 404;
- сохранение данных в SQLite;
- запуск frontend и backend через Docker Compose.

## Технологии

| Часть | Стек |
| --- | --- |
| Frontend | Vue 3, Vite, Vue Router, Axios |
| Backend | Python, FastAPI, Pydantic, SQLite |
| DevOps | Docker, Docker Compose, Nginx |
| Данные | SQLite-файл `data/tasks.db`, localStorage fallback |

## Структура проекта

```text
.
├── backend/
│   ├── Dockerfile
│   ├── main.py
│   ├── models.py
│   └── requirements.txt
├── data/
│   └── tasks.db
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
│       │   ├── AppFooter.vue
│       │   ├── AppHeader.vue
│       │   ├── BookForm.vue
│       │   ├── BookItem.vue
│       │   ├── BookList.vue
│       │   └── LayoutCard.vue
│       ├── router/
│       │   └── index.js
│       ├── views/
│       │   ├── About.vue
│       │   ├── BookDetail.vue
│       │   ├── BookEdit.vue
│       │   ├── BookNew.vue
│       │   ├── Books.vue
│       │   ├── BooksLayout.vue
│       │   ├── Home.vue
│       │   └── NotFound.vue
│       ├── App.vue
│       ├── main.js
│       └── style.css
├── docker-compose.yml
├── package.json
└── README.md
```

## Vue 3

В проекте используются:

- `v-for` для вывода списка книг в `BookList.vue`;
- `v-if` / `v-else-if` для состояний загрузки, ошибок и пустого списка;
- `v-model.trim` и `v-model.number` в форме книги;
- `computed` для фильтрации, сортировки, валидации и тематических подборок;
- `watch` в форме редактирования и детальной странице;
- `mounted` и `ref` для фокуса на поле названия в `BookForm.vue`;
- `props` в `BookItem.vue`, `BookList.vue`, `BookForm.vue`, `LayoutCard.vue`;
- события дочерних компонентов через `$emit`;
- обычный слот, именованный слот и scoped slot в `LayoutCard.vue`.

## Компоненты

| Компонент | Назначение |
| --- | --- |
| `AppHeader.vue` | Верхнее меню |
| `AppFooter.vue` | Нижняя панель |
| `BookList.vue` | Список книг |
| `BookItem.vue` | Отображение одной книги и действия |
| `BookForm.vue` | Форма создания и редактирования |
| `LayoutCard.vue` | Карточка со слотами |

## Маршрутизация

| Маршрут | Страница |
| --- | --- |
| `/` | Главная страница |
| `/books` | Каталог книг |
| `/books/new` | Создание книги |
| `/books/:id` | Детальная страница книги |
| `/books/:id/edit` | Редактирование книги |
| `/about` | Об авторе |
| `/:pathMatch(.*)*` | Страница 404 |

Раздел `/books` реализован как вложенный маршрут через `BooksLayout.vue`.

## Backend API

| Метод | Роут | Описание |
| --- | --- | --- |
| GET | `/api/health` | Проверка работы сервера |
| GET | `/api/books` | Получить список книг |
| GET | `/api/books/{id}` | Получить книгу по ID |
| POST | `/api/books` | Создать книгу |
| PUT | `/api/books/{id}` | Обновить книгу |
| DELETE | `/api/books/{id}` | Удалить книгу |

Пример тела запроса:

```json
{
  "title": "Новая книга",
  "author": "Имя автора",
  "description": "Описание",
  "publisher": "Эксмо",
  "pages": 320,
  "isbn": "978-5-00000-000-0",
  "language": "ru",
  "year": 2024,
  "category": "16+",
  "status": "available",
  "favorite": false,
  "reserved": false,
  "themes": ["классика", "роман"]
}
```

## Данные

Данные хранятся в SQLite-файле:

```text
data/tasks.db
```

При первом запуске backend создает таблицу `books` и добавляет стартовые книги. Для удобной демонстрации frontend также содержит fallback на `localStorage`, если FastAPI-сервер временно не запущен.

## Запуск frontend

```bash
npm install --prefix frontend
npm run dev
```

Frontend будет доступен по адресу:

```text
http://localhost:5173
```

Сборка:

```bash
npm run build
```

## Запуск backend

```bash
cd backend
pip install -r requirements.txt
py -3 -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Backend:

```text
http://localhost:8000
```

Swagger UI:

```text
http://localhost:8000/docs
```

## Запуск через Docker

```bash
docker compose build
docker compose up
```

После запуска:

| Сервис | Адрес |
| --- | --- |
| Frontend | `http://localhost` |
| Backend | `http://localhost:8000` |
| Swagger UI | `http://localhost:8000/docs` |

Остановка:

```bash
docker compose down
```

## Скриншоты интерфейса

В отчет рекомендуется добавить скриншоты:

- главная страница;
- список книг;
- фильтрация и сортировка;
  <img width="1920" height="923" alt="image" src="https://github.com/user-attachments/assets/4e12542b-1d64-49c5-b36c-907f040f4053" />

- форма создания;
  <img width="1153" height="820" alt="image" src="https://github.com/user-attachments/assets/ef436609-33b1-477f-a06c-7c0357688034" />

- форма редактирования;
  <img width="1166" height="797" alt="image" src="https://github.com/user-attachments/assets/5d5dd4bc-9f29-4cef-96ee-bc9087dec4e6" />

- страница 404.

Текущий скриншот приложения:

<img width="1919" height="973" alt="Скриншот ElectroLibrary" src="https://github.com/user-attachments/assets/287f8d46-a685-4966-a883-ee44c47b4531" />

## Пример кода

```vue
<BookItem
  v-for="book in books"
  :key="book.id"
  :book="book"
  @delete="$emit('delete', $event)"
  @toggle-status="$emit('toggle-status', $event)"
  @toggle-favorite="$emit('toggle-favorite', $event)"
/>
```

## Выводы

В ходе работы был создан прототип SPA-приложения на Vue 3 с серверной частью на FastAPI. Были отработаны компоненты, маршрутизация, формы, слоты, REST API, CRUD-операции, сохранение данных в SQLite и контейнеризация через Docker.
