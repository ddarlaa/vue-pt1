<template>
  <div class="book-detail">
    <div v-if="loading" class="loading">
      Загрузка...
    </div>

    <div v-else-if="error" class="error">
      {{ error }}
    </div>

    <div v-else-if="book" class="book-content">
      <div class="detail-actions">
        <button @click="$router.back()" class="btn btn-primary">← Назад</button>
        <router-link :to="{ name: 'book-edit', params: { id: book.id } }" class="btn">
          Редактировать
        </router-link>
      </div>
      
      <div class="book-header">
        <div class="book-cover-large">
          <img v-if="book.cover_url" :src="book.cover_url" :alt="book.title">
          <div v-else class="no-cover">📚</div>
        </div>
        
        <div class="book-info-detailed">
          <h1>{{ book.title }}</h1>
          <p class="author">Автор: {{ book.author }}</p>
          
          <div class="book-details">
            <p v-if="book.publisher"><strong>Издательство:</strong> {{ book.publisher }}</p>
            <p v-if="book.year"><strong>Год издания:</strong> {{ book.year }}</p>
            <p v-if="book.pages"><strong>Страниц:</strong> {{ book.pages }}</p>
            <p v-if="book.isbn"><strong>ISBN:</strong> {{ book.isbn }}</p>
            <p v-if="book.language"><strong>Язык:</strong> {{ book.language }}</p>
            <p><strong>Возрастной рейтинг:</strong> {{ book.category }}</p>
            <p><strong>Статус:</strong> {{ book.status === 'available' ? 'В наличии' : 'Выдана' }}</p>
            <p><strong>Избранное:</strong> {{ book.favorite ? 'Да' : 'Нет' }}</p>
            <p><strong>Бронь:</strong> {{ book.reserved ? 'Забронирована' : 'Нет' }}</p>
          </div>

          <div v-if="book.themes?.length" class="theme-row">
            <span v-for="theme in book.themes" :key="theme">{{ theme }}</span>
          </div>
        </div>
      </div>

      <div v-if="book.description" class="book-description">
        <h2>Описание</h2>
        <p>{{ book.description }}</p>
      </div>
    </div>
  </div>
</template>

<script>
import { bookAPI } from '../api'

export default {
  name: 'BookDetail',
  data() {
    return {
      book: null,
      loading: true,
      error: null
    }
  },
  computed: {
    bookId() {
      return this.$route.params.id
    }
  },
  watch: {
    bookId() {
      this.fetchBook()
    }
  },
  created() {
    this.fetchBook()
  },
  methods: {
    async fetchBook() {
      try {
        this.loading = true
        const response = await bookAPI.getBook(this.bookId)
        this.book = response.data
        this.error = null
      } catch (err) {
        this.error = 'Книга не найдена'
        console.error('Error fetching book:', err)
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.book-detail {
  padding: 1rem 0;
}

.detail-actions {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
}

.book-header {
  display: grid;
  grid-template-columns: 300px 1fr;
  gap: 2rem;
  margin-bottom: 2rem;
}

.book-cover-large {
  height: 400px;
  background: #f0f0f0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 8px;
  overflow: hidden;
}

.book-cover-large img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.no-cover {
  font-size: 6rem;
}

.book-info-detailed h1 {
  color: var(--primary-color);
  margin-bottom: 0.5rem;
}

.author {
  font-size: 1.2rem;
  color: #666;
  margin-bottom: 1.5rem;
}

.book-details p {
  margin-bottom: 0.5rem;
}

.theme-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1rem;
}

.theme-row span {
  background: #eef5ff;
  border-radius: 4px;
  color: var(--secondary-color);
  padding: 0.25rem 0.5rem;
}

.book-description {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.book-description h2 {
  margin-bottom: 1rem;
  color: var(--primary-color);
}

.book-description p {
  line-height: 1.8;
}

@media (max-width: 768px) {
  .book-header {
    grid-template-columns: 1fr;
  }
  
  .book-cover-large {
    height: 300px;
  }
}
</style>
