<template>
  <div id="app">
    <header class="app-header">
      <div class="container">
        <nav>
          <router-link to="/" class="logo">📚 ElectroLibrary</router-link>
          <div class="nav-links">
            <router-link to="/">Главная</router-link>
            <router-link to="/books">Каталог</router-link>
            <router-link to="/books/new">Добавить книгу</router-link>
            <router-link to="/about">Об авторе</router-link>
          </div>
        </nav>
      </div>
    </header>

    <main class="main-content">
      <div class="container">
        <router-view />
      </div>
    </main>

    <footer class="app-footer">
      <div class="container">
        <p>&copy; 2024 ElectroLibrary. Все права защищены.</p>
      </div>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'App'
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
}

.logo {
  font-size: 1.5rem;
  font-weight: bold;
  color: white;
  text-decoration: none;
}

.nav-links {
  display: flex;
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

.main-content {
  flex: 1;
  padding: 2rem 0;
}

.app-footer {
  background: var(--primary-color);
  color: white;
  text-align: center;
  padding: 1rem 0;
  margin-top: auto;
}
</style>
