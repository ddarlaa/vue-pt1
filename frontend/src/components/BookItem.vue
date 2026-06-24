<template>
  <article class="book-item">
    <div class="book-cover">
      <img v-if="book.cover_url" :src="book.cover_url" :alt="book.title">
      <div v-else class="no-cover">📚</div>
    </div>

    <div class="book-info">
      <div class="title-row">
        <h3>{{ book.title }}</h3>
        <button class="icon-btn" type="button" @click="$emit('toggle-favorite', book)">
          {{ book.favorite ? '♥' : '♡' }}
        </button>
      </div>

      <p class="author">{{ book.author }}</p>
      <p v-if="book.description" class="description">{{ book.description }}</p>

      <div class="book-meta">
        <span v-if="book.publisher">Издательство: {{ book.publisher }}</span>
        <span v-if="book.year">Год: {{ book.year }}</span>
        <span v-if="book.pages">Страниц: {{ book.pages }}</span>
        <span>Рейтинг: {{ book.category }}</span>
      </div>

      <div class="tag-row">
        <span class="status" :class="book.status">
          {{ book.status === 'available' ? 'В наличии' : 'Выдана' }}
        </span>
        <span v-if="book.reserved" class="status reserved">Забронирована</span>
        <span v-for="theme in book.themes" :key="theme" class="theme">{{ theme }}</span>
      </div>
    </div>

    <div class="book-actions">
      <router-link :to="{ name: 'book-detail', params: { id: book.id } }" class="btn btn-primary">
        Подробнее
      </router-link>
      <button type="button" class="btn" @click="$emit('edit', book)">Редактировать</button>
      <button type="button" class="btn" @click="$emit('toggle-status', book)">Изменить статус</button>
      <button type="button" class="btn" @click="$emit('toggle-reserved', book)">
        {{ book.reserved ? 'Снять бронь' : 'Забронировать' }}
      </button>
      <button type="button" class="btn btn-danger" @click="$emit('delete', book)">Удалить</button>
    </div>
  </article>
</template>

<script>
export default {
  name: 'BookItem',
  props: {
    book: {
      type: Object,
      required: true
    }
  },
  emits: ['edit', 'delete', 'toggle-status', 'toggle-favorite', 'toggle-reserved']
}
</script>

<style scoped>
.book-item {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  display: grid;
  grid-template-columns: 160px 1fr;
  gap: 1rem;
  overflow: hidden;
}

.book-cover {
  background: #f0f0f0;
  min-height: 230px;
}

.book-cover img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.no-cover {
  align-items: center;
  display: flex;
  font-size: 4rem;
  height: 100%;
  justify-content: center;
}

.book-info {
  padding: 1rem 1rem 0 0;
}

.title-row {
  align-items: flex-start;
  display: flex;
  gap: 1rem;
  justify-content: space-between;
}

.title-row h3 {
  color: var(--primary-color);
  margin-bottom: 0.4rem;
}

.icon-btn {
  background: none;
  border: none;
  color: var(--danger-color);
  cursor: pointer;
  font-size: 1.8rem;
  line-height: 1;
}

.author {
  color: #666;
  font-style: italic;
  margin-bottom: 0.5rem;
}

.description {
  color: #666;
  margin-bottom: 0.75rem;
}

.book-meta {
  color: #666;
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  font-size: 0.9rem;
  margin-bottom: 0.75rem;
}

.tag-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.status,
.theme {
  border-radius: 4px;
  font-size: 0.85rem;
  padding: 0.25rem 0.5rem;
}

.status.available {
  background: #eafaf1;
  color: var(--success-color);
}

.status.borrowed {
  background: #fff3cd;
  color: #8a6d00;
}

.status.reserved,
.theme {
  background: #eef5ff;
  color: var(--secondary-color);
}

.book-actions {
  border-top: 1px solid #eee;
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  grid-column: 1 / -1;
  padding: 1rem;
}

@media (max-width: 760px) {
  .book-item {
    grid-template-columns: 1fr;
  }

  .book-info {
    padding: 1rem;
  }
}
</style>
