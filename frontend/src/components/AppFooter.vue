<template>
  <footer class="app-footer">
    <div class="container">
      <p>&copy; 2026 ElectroLibrary. Учебный SPA-проект на Vue 3 и FastAPI.</p>
    </div>
  </footer>
</template>

<script>
export default {
  name: 'AppFooter'
}
</script>

<style scoped>
.app-footer {
  background: var(--primary-color);
  color: white;
  text-align: center;
  padding: 1rem 0;
  margin-top: auto;
}
</style>
