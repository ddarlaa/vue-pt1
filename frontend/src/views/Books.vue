<template>
  <div class="books-page">
    <div class="page-header">
      <h1>📖 Каталог книг</h1>
      <router-link to="/books/new" class="btn btn-success">+ Добавить книгу</router-link>
    </div>

    <div v-if="loading" class="loading">
      Загрузка книг...
    </div>

    <div v-else-if="error" class="error">
      {{ error }}
    </div>

    <div v-else-if="books.length === 0" class="empty-state">
      <p>📭 В каталоге пока нет книг</p>
      <router-link to="/books/new" class="btn btn-primary">Добавить первую книгу</router-link>
    </div>

    <div v-else class="books-grid">
      <div v-for="book in books" :key="book.id" class="book-card">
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
    </div>
  </div>
</template>

<script>
import { bookAPI } from '../api'

export default {
  name: 'Books',
  data() {
    return {
      books: [],
      loading: true,
      error: null
    }
  },
  async created() {
    await this.fetchBooks()
  },
  methods: {
    async fetchBooks() {
      try {
        this.loading = true
        const response = await bookAPI.getBooks()
        this.books = response.data
        this.error = null
      } catch (err) {
        this.error = 'Ошибка при загрузке книг. Пожалуйста, попробуйте позже.'
        console.error('Error fetching books:', err)
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.books-page {
  padding: 1rem 0;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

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

.empty-state {
  text-align: center;
  padding: 3rem;
}

.empty-state p {
  font-size: 1.2rem;
  color: #666;
  margin-bottom: 1rem;
}
</style>