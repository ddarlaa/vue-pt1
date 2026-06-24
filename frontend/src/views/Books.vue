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
      <BookCard v-for="book in books" :key="book.id" :book="book" />
    </div>
  </div>
</template>

<script>
import { bookAPI } from '../api'
import BookCard from '../components/BookCard.vue'

export default {
  name: 'Books',
  components: {
    BookCard
  },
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
