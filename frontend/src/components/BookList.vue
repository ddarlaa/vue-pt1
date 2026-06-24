<template>
  <div class="book-list">
    <BookItem
      v-for="book in books"
      :key="book.id"
      :book="book"
      @edit="$emit('edit', $event)"
      @delete="$emit('delete', $event)"
      @toggle-status="$emit('toggle-status', $event)"
      @toggle-favorite="$emit('toggle-favorite', $event)"
      @toggle-reserved="$emit('toggle-reserved', $event)"
    />
  </div>
</template>

<script>
import BookItem from './BookItem.vue'

export default {
  name: 'BookList',
  components: {
    BookItem
  },
  props: {
    books: {
      type: Array,
      required: true
    }
  },
  emits: ['edit', 'delete', 'toggle-status', 'toggle-favorite', 'toggle-reserved']
}
</script>

<style scoped>
.book-list {
  display: grid;
  gap: 1rem;
}
</style>
