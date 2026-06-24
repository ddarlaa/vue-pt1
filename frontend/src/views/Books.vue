<template>
  <div class="books-page">
    <div class="page-header">
      <h1>Каталог книг</h1>
      <router-link :to="{ name: 'book-new' }" class="btn btn-success">Добавить книгу</router-link>
    </div>

    <LayoutCard title="Фильтры каталога" class="filters-card">
      <template #header="{ title }">
        <h2>{{ title }}</h2>
      </template>

      <div class="filters-grid">
        <div class="form-group">
          <label for="book-search">Поиск</label>
          <input
            id="book-search"
            v-model.trim="searchQuery"
            type="search"
            placeholder="Название, автор, издательство или ISBN"
          >
        </div>

        <div class="form-group">
          <label for="status-filter">Статус</label>
          <select id="status-filter" v-model="statusFilter">
            <option value="all">Все</option>
            <option value="available">В наличии</option>
            <option value="borrowed">Выдана</option>
            <option value="reserved">Забронированные</option>
            <option value="favorite">Избранные</option>
          </select>
        </div>

        <div class="form-group">
          <label for="sort-mode">Сортировка</label>
          <select id="sort-mode" v-model="sortMode">
            <option value="created_desc">По дате добавления</option>
            <option value="title_asc">По алфавиту</option>
          </select>
        </div>
      </div>

      <template #footer>
        <p>Найдено книг: {{ visibleBooks.length }}</p>
      </template>
    </LayoutCard>

    <div v-if="collections.length" class="collections">
      <h2>Подборки по тематике</h2>
      <div class="collection-list">
        <button
          v-for="collection in collections"
          :key="collection.theme"
          type="button"
          class="collection-chip"
          @click="searchQuery = collection.theme"
        >
          {{ collection.theme }} · {{ collection.count }}
        </button>
      </div>
    </div>

    <div v-if="loading" class="loading">Загрузка книг...</div>

    <div v-else-if="error" class="error">{{ error }}</div>

    <div v-else-if="books.length === 0" class="empty-state">
      <p>В каталоге пока нет книг</p>
      <router-link :to="{ name: 'book-new' }" class="btn btn-primary">Добавить первую книгу</router-link>
    </div>

    <div v-else-if="visibleBooks.length === 0" class="empty-state">
      <p>По выбранным условиям ничего не найдено</p>
      <button type="button" class="btn btn-primary" @click="resetFilters">Сбросить фильтры</button>
    </div>

    <BookList
      v-else
      :books="visibleBooks"
      @edit="editBook"
      @delete="deleteBook"
      @toggle-status="toggleStatus"
      @toggle-favorite="toggleFavorite"
      @toggle-reserved="toggleReserved"
    />
  </div>
</template>

<script>
import { bookAPI } from '../api'
import BookList from '../components/BookList.vue'
import LayoutCard from '../components/LayoutCard.vue'

export default {
  name: 'Books',
  components: {
    BookList,
    LayoutCard
  },
  data() {
    return {
      books: [],
      searchQuery: '',
      statusFilter: 'all',
      sortMode: 'created_desc',
      loading: true,
      error: null
    }
  },
  computed: {
    filteredBooks() {
      const query = this.searchQuery.toLowerCase()

      return this.books.filter((book) => {
        const statusMatches =
          this.statusFilter === 'all' ||
          book.status === this.statusFilter ||
          (this.statusFilter === 'reserved' && book.reserved) ||
          (this.statusFilter === 'favorite' && book.favorite)

        const searchableText = [
          book.title,
          book.author,
          book.description,
          book.publisher,
          book.isbn,
          ...(book.themes || [])
        ].filter(Boolean).join(' ').toLowerCase()

        return statusMatches && (!query || searchableText.includes(query))
      })
    },
    visibleBooks() {
      return [...this.filteredBooks].sort((first, second) => {
        if (this.sortMode === 'title_asc') {
          return first.title.localeCompare(second.title, 'ru')
        }

        return new Date(second.created_at) - new Date(first.created_at)
      })
    },
    collections() {
      const groups = this.books.reduce((acc, book) => {
        ;(book.themes || []).forEach((theme) => {
          acc[theme] = (acc[theme] || 0) + 1
        })

        return acc
      }, {})

      return Object.entries(groups).map(([theme, count]) => ({ theme, count }))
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
    },
    editBook(book) {
      this.$router.push({ name: 'book-edit', params: { id: book.id } })
    },
    async deleteBook(book) {
      const confirmed = window.confirm(`Удалить книгу "${book.title}"?`)

      if (!confirmed) return

      await bookAPI.deleteBook(book.id)
      this.books = this.books.filter((item) => item.id !== book.id)
    },
    async updateBookState(book, patch) {
      const updatedBook = { ...book, ...patch }
      const response = await bookAPI.updateBook(book.id, updatedBook)
      this.books = this.books.map((item) => item.id === book.id ? response.data : item)
    },
    toggleStatus(book) {
      this.updateBookState(book, {
        status: book.status === 'available' ? 'borrowed' : 'available'
      })
    },
    toggleFavorite(book) {
      this.updateBookState(book, {
        favorite: !book.favorite
      })
    },
    toggleReserved(book) {
      this.updateBookState(book, {
        reserved: !book.reserved
      })
    },
    resetFilters() {
      this.searchQuery = ''
      this.statusFilter = 'all'
      this.sortMode = 'created_desc'
    }
  }
}
</script>

<style scoped>
.books-page {
  padding: 1rem 0;
}

.page-header {
  align-items: center;
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  margin-bottom: 2rem;
}

.filters-card {
  margin-bottom: 2rem;
}

.filters-card h2,
.collections h2 {
  color: var(--primary-color);
}

.filters-grid {
  display: grid;
  gap: 1rem;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
}

.collections {
  margin-bottom: 2rem;
}

.collection-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 0.75rem;
}

.collection-chip {
  background: #eef5ff;
  border: 1px solid #cfe3ff;
  border-radius: 4px;
  color: var(--secondary-color);
  cursor: pointer;
  padding: 0.45rem 0.65rem;
}

.empty-state {
  text-align: center;
  padding: 3rem;
}

.empty-state p {
  color: #666;
  font-size: 1.2rem;
  margin-bottom: 1rem;
}
</style>
