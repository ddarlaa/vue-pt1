<template>
  <div id="app">
    <AppHeader />

    <main class="main-content">
      <div class="container">
        <router-view />
      </div>
    </main>

    <AppFooter />
  </div>
</template>

<script>
import AppFooter from './components/AppFooter.vue'
import AppHeader from './components/AppHeader.vue'

export default {
  name: 'App',
  components: {
    AppFooter,
    AppHeader
  }
}
</script>

<style scoped>
.main-content {
  flex: 1;
  padding: 2rem 0;
}
</style>
