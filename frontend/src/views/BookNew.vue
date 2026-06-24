<template>
  <div class="book-new">
    <h1>Добавление новой книги</h1>

    <BookForm
      submit-label="Создать книгу"
      @submit="submitBook"
      @cancel="$router.push({ name: 'books' })"
    />
  </div>
</template>

<script>
import { bookAPI } from '../api'
import BookForm from '../components/BookForm.vue'

export default {
  name: 'BookNew',
  components: {
    BookForm
  },
  methods: {
    async submitBook(book) {
      try {
        await bookAPI.createBook(book)
        this.$router.push({ name: 'books' })
      } catch (err) {
        console.error('Error creating book:', err)
        alert('Ошибка при создании книги')
      }
    }
  }
}
</script>

<style scoped>
.book-new {
  max-width: 900px;
  margin: 0 auto;
}

h1 {
  margin-bottom: 2rem;
}
</style>
