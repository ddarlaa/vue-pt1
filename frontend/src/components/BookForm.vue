<template>
  <form class="book-form card" @submit.prevent="submitForm">
    <div class="form-grid">
      <div class="form-group">
        <label for="title">Заголовок *</label>
        <input id="title" ref="titleInput" v-model.trim="form.title" type="text" required>
      </div>

      <div class="form-group">
        <label for="author">Автор *</label>
        <input id="author" v-model.trim="form.author" type="text" required>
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
        <label for="year">Год издания</label>
        <input id="year" v-model.number="form.year" type="number" min="1000" max="2100">
      </div>

      <div class="form-group">
        <label for="pages">Количество страниц</label>
        <input id="pages" v-model.number="form.pages" type="number" min="1">
      </div>

      <div class="form-group">
        <label for="isbn">ISBN</label>
        <input id="isbn" v-model.trim="form.isbn" type="text">
      </div>

      <div class="form-group">
        <label for="themes">Тематики</label>
        <input id="themes" v-model.trim="themesText" type="text" placeholder="классика, история">
      </div>

      <div class="form-group">
        <label for="status">Статус</label>
        <select id="status" v-model="form.status">
          <option value="available">В наличии</option>
          <option value="borrowed">Выдана</option>
        </select>
      </div>
    </div>

    <div class="form-group">
      <label>Категория</label>
      <div class="radio-row">
        <label><input v-model="form.category" type="radio" value="0+"> 0+</label>
        <label><input v-model="form.category" type="radio" value="6+"> 6+</label>
        <label><input v-model="form.category" type="radio" value="12+"> 12+</label>
        <label><input v-model="form.category" type="radio" value="16+"> 16+</label>
        <label><input v-model="form.category" type="radio" value="18+"> 18+</label>
      </div>
    </div>

    <div class="form-group">
      <label for="description">Описание</label>
      <textarea id="description" v-model.trim="form.description" rows="5"></textarea>
    </div>

    <div class="form-group">
      <label for="cover">Обложка JPG</label>
      <input id="cover" type="file" accept=".jpg,.jpeg,image/jpeg" @change="handleCoverChange">
      <p v-if="coverError" class="form-error">{{ coverError }}</p>
    </div>

    <div class="checkbox-row">
      <label><input v-model="form.favorite" type="checkbox"> В избранном</label>
      <label><input v-model="form.reserved" type="checkbox"> Забронирована</label>
    </div>

    <p v-if="validationMessage" class="form-error">{{ validationMessage }}</p>

    <div class="form-actions">
      <button type="submit" class="btn btn-success" :disabled="!isFormValid">
        {{ submitLabel }}
      </button>
      <button type="button" class="btn" @click="$emit('cancel')">Отмена</button>
    </div>
  </form>
</template>

<script>
const emptyBook = {
  title: '',
  author: '',
  description: '',
  publisher: '',
  pages: null,
  cover_url: '',
  isbn: '',
  language: 'ru',
  year: null,
  category: '16+',
  status: 'available',
  favorite: false,
  reserved: false,
  themes: []
}

export default {
  name: 'BookForm',
  props: {
    initialBook: {
      type: Object,
      default: () => ({})
    },
    submitLabel: {
      type: String,
      default: 'Сохранить'
    }
  },
  emits: ['submit', 'cancel'],
  data() {
    return {
      form: { ...emptyBook, ...this.initialBook },
      themesText: (this.initialBook.themes || []).join(', '),
      coverError: ''
    }
  },
  computed: {
    isFormValid() {
      return this.form.title.length >= 2 && this.form.author.length >= 2
    },
    validationMessage() {
      if (!this.form.title || !this.form.author) {
        return 'Заполните название и автора.'
      }

      if (!this.isFormValid) {
        return 'Название и автор должны быть длиннее одного символа.'
      }

      return ''
    }
  },
  watch: {
    initialBook: {
      handler(book) {
        this.form = { ...emptyBook, ...book }
        this.themesText = (book.themes || []).join(', ')
      },
      deep: true
    }
  },
  mounted() {
    this.$refs.titleInput?.focus()
  },
  methods: {
    handleCoverChange(event) {
      const file = event.target.files[0]
      this.coverError = ''

      if (!file) return

      if (!file.type.includes('jpeg')) {
        this.coverError = 'Можно загрузить только JPG-обложку.'
        event.target.value = ''
        return
      }

      const reader = new FileReader()
      reader.onload = () => {
        this.form.cover_url = reader.result
      }
      reader.readAsDataURL(file)
    },
    submitForm() {
      if (!this.isFormValid) return

      this.$emit('submit', {
        ...this.form,
        themes: this.themesText
          .split(',')
          .map((theme) => theme.trim())
          .filter(Boolean)
      })
    }
  }
}
</script>

<style scoped>
.book-form {
  padding: 2rem;
}

.form-grid {
  display: grid;
  gap: 1rem;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
}

.radio-row,
.checkbox-row,
.form-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.radio-row label,
.checkbox-row label {
  cursor: pointer;
}

.radio-row input,
.checkbox-row input {
  width: auto;
}

.form-error {
  color: var(--danger-color);
  margin: 0.5rem 0;
}

.form-actions {
  margin-top: 1.5rem;
}

.form-actions .btn:last-child {
  background: #95a5a6;
  color: white;
}
</style>
