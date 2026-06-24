<template>
  <div class="home">
    <div class="hero">
      <h1>Добро пожаловать в ElectroLibrary</h1>
      <p>Ваша персональная электронная библиотека</p>
    </div>

    <div class="features">
      <div class="feature-card">
        <div class="feature-icon">📚</div>
        <h3>Большая коллекция</h3>
        <p>Тысячи книг в одном месте</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">🔍</div>
        <h3>Удобный поиск</h3>
        <p>Быстро находите нужные книги</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">📱</div>
        <h3>Доступность</h3>
        <p>Читайте где угодно и когда угодно</p>
      </div>
    </div>

    <div class="actions">
      <router-link :to="{ name: 'books' }" class="btn btn-primary">Перейти в каталог</router-link>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Home'
}
</script>

<style scoped>
.hero {
  text-align: center;
  padding: 3rem 0;
}

.hero h1 {
  font-size: 2.5rem;
  color: var(--primary-color);
  margin-bottom: 1rem;
}

.hero p {
  font-size: 1.2rem;
  color: #666;
}

.features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
  margin: 2rem 0;
}

.feature-card {
  text-align: center;
  padding: 2rem;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  transition: transform 0.3s;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.feature-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.feature-card h3 {
  color: var(--primary-color);
  margin-bottom: 0.5rem;
}

.actions {
  text-align: center;
  margin-top: 2rem;
}
</style>
