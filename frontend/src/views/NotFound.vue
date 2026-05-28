<template>
  <div class="not-found">
    <div class="error-code">404</div>
    <h1>Страница не найдена</h1>
    <p>Извините, но запрашиваемая страница не существует.</p>
    <router-link to="/" class="btn btn-primary">Вернуться на главную</router-link>
  </div>
</template>

<script>
export default {
  name: 'NotFound'
}
</script>

<style scoped>
.not-found {
  text-align: center;
  padding: 4rem 0;
}

.error-code {
  font-size: 8rem;
  font-weight: bold;
  color: var(--danger-color);
  line-height: 1;
  margin-bottom: 1rem;
}

h1 {
  font-size: 2rem;
  color: var(--primary-color);
  margin-bottom: 1rem;
}

p {
  color: #666;
  margin-bottom: 2rem;
}
</style>