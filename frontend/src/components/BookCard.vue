<template>
  <div class="book-card">
    <div class="book-cover">
      <img v-if="book.cover_url" :src="book.cover_url" :alt="book.title">
      <div v-else class="no-cover">📚</div>
    </div>

    <div class="book-info">
      <h3>{{ book.title }}</h3>
      <p class="author">{{ book.author }}</p>
      <p v-if="book.description" class="description">{{ book.description }}</p>

      <div class="book-meta">
        <span v-if="book.publisher">📖 {{ book.publisher }}</span>
        <span v-if="book.pages">📄 {{ book.pages }} стр.</span>
      </div>
    </div>

    <div class="book-actions">
      <router-link :to="`/books/${book.id}`" class="btn btn-primary">Подробнее</router-link>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BookCard',
  props: {
    book: {
      type: Object,
      required: true
    }
  }
}
</script>

<style scoped>
.book-card {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  overflow: hidden;
  transition: transform 0.3s, box-shadow 0.3s;
}

.book-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 8px rgba(0,0,0,0.2);
}

.book-cover {
  height: 200px;
  background: #f0f0f0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.book-cover img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.no-cover {
  font-size: 4rem;
}

.book-info {
  padding: 1rem;
}

.book-info h3 {
  margin-bottom: 0.5rem;
  color: var(--primary-color);
}

.author {
  color: #666;
  font-style: italic;
  margin-bottom: 0.5rem;
}

.description {
  font-size: 0.9rem;
  color: #666;
  margin-bottom: 0.5rem;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.book-meta {
  display: flex;
  gap: 1rem;
  font-size: 0.85rem;
  color: #888;
}

.book-actions {
  padding: 1rem;
  border-top: 1px solid #eee;
  text-align: center;
}
</style>
