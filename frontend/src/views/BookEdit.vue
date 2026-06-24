<template>
  <div class="book-edit">
    <h1>Редактирование книги</h1>

    <div v-if="loading" class="loading">Загрузка...</div>
    <div v-else-if="error" class="error">{{ error }}</div>

    <BookForm
      v-else
      :initial-book="book"
      submit-label="Сохранить изменения"
      @submit="submitBook"
      @cancel="$router.push({ name: 'books' })"
    />
  </div>
</template>

<script>
import { bookAPI } from '../api'
import BookForm from '../components/BookForm.vue'

export default {
  name: 'BookEdit',
  components: {
    BookForm
  },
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
  async created() {
    await this.fetchBook()
  },
  methods: {
    async fetchBook() {
      try {
        this.loading = true
        const response = await bookAPI.getBook(this.bookId)
        this.book = response.data
      } catch (err) {
        this.error = 'Книга не найдена'
      } finally {
        this.loading = false
      }
    },
    async submitBook(book) {
      try {
        await bookAPI.updateBook(this.bookId, book)
        this.$router.push({ name: 'book-detail', params: { id: this.bookId } })
      } catch (err) {
        console.error('Error updating book:', err)
        alert('Ошибка при сохранении книги')
      }
    }
  }
}
</script>

<style scoped>
.book-edit {
  max-width: 900px;
  margin: 0 auto;
}

h1 {
  margin-bottom: 2rem;
}
</style>
