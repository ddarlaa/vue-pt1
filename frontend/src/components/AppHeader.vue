<template>
  <header class="app-header">
    <div class="container">
      <nav>
        <router-link :to="{ name: 'home' }" class="logo">📚 ElectroLibrary</router-link>

        <div class="nav-links">
          <router-link :to="{ name: 'home' }">Главная</router-link>
          <router-link :to="{ name: 'books' }">Каталог</router-link>
          <router-link :to="{ name: 'book-new' }">Добавить книгу</router-link>
          <router-link :to="{ name: 'about' }">Об авторе</router-link>
        </div>
      </nav>
    </div>
  </header>
</template>

<script>
export default {
  name: 'AppHeader'
}
</script>

<style scoped>
.app-header {
  background: var(--primary-color);
  color: white;
  padding: 1rem 0;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

.logo {
  font-size: 1.5rem;
  font-weight: bold;
  color: white;
  text-decoration: none;
  white-space: nowrap;
}

.nav-links {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;
}

.nav-links a {
  color: #ecf0f1;
  text-decoration: none;
  padding: 0.5rem 0;
  transition: color 0.3s;
  position: relative;
}

.nav-links a:hover,
.nav-links a.router-link-exact-active {
  color: var(--secondary-color);
}

.nav-links a.router-link-exact-active::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 2px;
  background: var(--secondary-color);
}

@media (max-width: 760px) {
  nav {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
