<template>
  <div class="about-page">
    <LayoutCard title="Об авторе">
      <template #header="{ title }">
        <h1>{{ title }}</h1>
      </template>

      <p>
        Проект ElectroLibrary создан как учебный прототип электронной библиотеки
        с frontend на Vue 3 и backend на FastAPI.
      </p>

      <template #footer="{ title }">
        <p>{{ title }} · SPA, REST API, Docker и SQLite</p>
      </template>
    </LayoutCard>

    <section class="about-grid">
      <LayoutCard title="Цель проекта">
        <template #header="{ title }">
          <h2>{{ title }}</h2>
        </template>

        <p>
          Показать базовую структуру SPA-приложения: страницы, компоненты,
          клиентскую маршрутизацию, запросы к серверу, формы и работу с данными.
        </p>
      </LayoutCard>

      <LayoutCard title="Что реализовано">
        <template #header="{ title }">
          <h2>{{ title }}</h2>
        </template>

        <ul>
          <li>каталог книг;</li>
          <li>поиск, фильтрация и сортировка;</li>
          <li>создание и редактирование книг;</li>
          <li>избранное, статус и бронирование;</li>
          <li>REST API с CRUD-роутами;</li>
          <li>SQLite-хранилище и Docker-конфигурация.</li>
        </ul>
      </LayoutCard>
    </section>
  </div>
</template>

<script>
import LayoutCard from '../components/LayoutCard.vue'

export default {
  name: 'About',
  components: {
    LayoutCard
  }
}
</script>

<style scoped>
.about-page {
  display: grid;
  gap: 1.5rem;
  padding: 1rem 0;
}

h1,
h2 {
  color: var(--primary-color);
}

p,
li {
  color: #555;
}

.about-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}

ul {
  padding-left: 1.2rem;
}
</style>
