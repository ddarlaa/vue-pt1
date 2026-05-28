<template>
  <div class="book-new">
    <h1>➕ Добавление новой книги</h1>

    <form @submit.prevent="submitBook" class="book-form card">
      <div class="form-group">
        <label for="title">Название *</label>
        <input 
          id="title"
          v-model.trim="form.title"
          type="text"
          required
          placeholder="Введите название книги"
        >
      </div>

      <div class="form-group">
        <label for="author">Автор *</label>
        <input 
          id="author"
          v-model.trim="form.author"
          type="text"
          required
          placeholder="Введите имя автора"
        >
      </div>

      <div class="form-group">
        <label for="description">Описание</label>
        <textarea 
          id="description"
          v-model.trim="form.description"
          rows="4"
          placeholder="Краткое описание книги"
        ></textarea>
      </div>

      <div class="form-group">
        <label for="publisher">Издательство</label>
        <select id="publisher" v-model="form.publisher">
          <option value="">Выберите издательство</option>
          <option value="Эксмо">Эксмо</option>
          <option value="АСТ">АСТ</option>
          <option value="Питер">Питер</option>
          <option value="Альпина Паблишер">Альпина Паблишер</option>
          <option value="МИФ">МИФ</option>
          <option value="Другое">Другое</option>
        </select>
      </div>

      <div class="form-group">
        <label for="pages">Количество страниц</label>
        <input 
          id="pages"
          v-model.number="form.pages"
          type="number"
          min="1"
          placeholder="Количество страниц"
        >
      </div>

      <div class="form-actions">
        <button type="submit" class="btn btn-success" :disabled="!isFormValid">
          Создать книгу
        </button>
        <button type="button" @click="$router.push('/books')" class="btn">
          Отмена
        </button>
      </div>
    </form>
  </div>
</template>

<script>
import { bookAPI } from '../api'

export default {
  name: 'BookNew',
  data() {
    return {
      form: {
        title: '',
        author: '',
        description: '',
        publisher: '',
        pages: null
      }
    }
  },
  computed: {
    isFormValid() {
      return this.form.title && this.form.author
    }
  },
  methods: {
    async submitBook() {
      if (!this.isFormValid) return

      try {
        await bookAPI.createBook(this.form)
        this.$router.push('/books')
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
  max-width: 600px;
  margin: 0 auto;
}

h1 {
  margin-bottom: 2rem;
}

.book-form {
  padding: 2rem;
}

.form-actions {
  display: flex;
  gap: 1rem;
  margin-top: 1.5rem;
}

.form-actions .btn:last-child {
  background: #95a5a6;
  color: white;
}
</style>