<template>
  <div class="books-page">
    <div class="page-header">
      <h1>📖 Каталог книг</h1>
      <router-link to="/books/new" class="btn btn-success">+ Добавить книгу</router-link>
    </div>

    <div class="search-panel card">
      <label for="book-search">Поиск по каталогу</label>
      <input
        id="book-search"
        v-model.trim="searchQuery"
        type="search"
        placeholder="Название, автор, издательство или ISBN"
      >
      <p v-if="searchQuery" class="search-result">
        Найдено: {{ filteredBooks.length }}
      </p>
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

    <div v-else-if="filteredBooks.length === 0" class="empty-state">
      <p>По запросу "{{ searchQuery }}" ничего не найдено</p>
      <button type="button" class="btn btn-primary" @click="searchQuery = ''">Сбросить поиск</button>
    </div>

    <div v-else class="books-grid">
      <BookCard v-for="book in filteredBooks" :key="book.id" :book="book" />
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
      searchQuery: '',
      loading: true,
      error: null
    }
  },
  computed: {
    filteredBooks() {
      const query = this.searchQuery.toLowerCase()

      if (!query) {
        return this.books
      }

      return this.books.filter((book) => {
        const searchableText = [
          book.title,
          book.author,
          book.description,
          book.publisher,
          book.isbn
        ].filter(Boolean).join(' ').toLowerCase()

        return searchableText.includes(query)
      })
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

.search-panel {
  margin-bottom: 2rem;
}

.search-panel label {
  display: block;
  font-weight: 600;
  margin-bottom: 0.5rem;
  color: var(--primary-color);
}

.search-panel input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  font-size: 1rem;
}

.search-result {
  color: #666;
  margin-top: 0.5rem;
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
