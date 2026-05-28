# Электронная библиотека (ElectroLibrary) - Часть 1

Прототип SPA-приложения на Vue 3 + FastAPI

**Автор:** Пугина Дарья 
**Группа:** Р3269  

---

## 🎯 Что сделано

1. Создан проект через `npm create vite@latest`
2. Настроен Dockerfile для фронтенда
3. Настроен Vite для сборки
4. Приложение собрано через `npm run build`
5. Реализован сервер на FastAPI с роутами GET и POST
6. Добавлены моковые данные книг

---

## 🛠 Технологии

- **Frontend:** Vue 3, Vite, Vue Router
- **Backend:** Python, FastAPI
- **DevOps:** Docker, Nginx

---

## 📁 Структура проекта
├── frontend/ # Vue 3 приложение
│ ├── src/
│ │ ├── views/ # Страницы
│ │ ├── router/ # Маршрутизация
│ │ ├── api/ # API клиент
│ │ └── App.vue
│ ├── Dockerfile
│ ├── nginx.conf
│ ├── vite.config.js
│ └── index.html
├── backend/ # FastAPI сервер
│ ├── main.py # API с роутами
│ ├── requirements.txt
│ └── Dockerfile
├── docs/imgs/ # Скриншоты
└── docker-compose.yml


## 🚀 Запуск проекта

### Локально

**Бэкенд:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Фронтенд:

```bash
cd frontend
npm install
npm run dev
Приложение: http://localhost:5173
API: http://localhost:8000
```

Сборка
```bash
cd frontend
npm run build
Docker
bash
docker-compose up --build
```

Приложение: http://localhost

🔌 API роуты
Метод	Путь	Описание
GET	/api/books	Получить все книги
POST	/api/books	Добавить новую книгу
Пример POST запроса:
json
{
  "title": "Название",
  "author": "Автор",
  "description": "Описание",
  "publisher": "Издательство",
  "pages": 300
}
📸 Скриншоты
Запуск через npm run dev
https://docs/imgs/dev-server.png

Главная страница
https://docs/imgs/home.png

Каталог книг
https://docs/imgs/books.png

Добавление книги
https://docs/imgs/new-book.png

📊 Моковые данные
Использованы данные о книгах:

Война и мир (Л. Толстой)

Преступление и наказание (Ф. Достоевский)

1984 (Дж. Оруэлл)

Мастер и Маргарита (М. Булгаков)

To Kill a Mockingbird (H. Lee)

📝 Выводы
Освоено:

Создание Vue 3 проекта через Vite

Настройка Docker для фронтенда и бэкенда

Сборка проекта для production

Создание REST API на FastAPI

Работа с моковыми данными

Контейнеризация приложения
