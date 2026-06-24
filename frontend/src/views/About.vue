<template>
  <div class="about-page">
    <section class="about-hero card">
      <h1>Об авторе</h1>
      <p>
        Проект ElectroLibrary создан как учебный прототип электронной библиотеки
        с frontend на Vue 3 и backend на FastAPI.
      </p>
    </section>

    <section class="about-grid">
      <div class="card">
        <h2>Цель проекта</h2>
        <p>
          Показать базовую структуру SPA-приложения: страницы, компоненты,
          клиентскую маршрутизацию, запросы к серверу и работу с моковыми данными.
        </p>
      </div>

      <div class="card">
        <h2>Что реализовано</h2>
        <ul>
          <li>каталог книг;</li>
          <li>детальная страница книги;</li>
          <li>форма добавления книги;</li>
          <li>REST API с GET и POST роутами;</li>
          <li>Docker-конфигурация для запуска проекта.</li>
        </ul>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  name: 'About'
}
</script>

<style scoped>
.about-page {
  padding: 1rem 0;
}

.about-hero {
  margin-bottom: 1.5rem;
}

.about-hero h1,
.card h2 {
  color: var(--primary-color);
  margin-bottom: 1rem;
}

.about-hero p,
.card p,
.card li {
  color: #555;
}

.about-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}

.card ul {
  padding-left: 1.2rem;
}
</style>
