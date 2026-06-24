<template>
  <section class="layout-card">
    <header v-if="$slots.header" class="layout-card-header">
      <slot name="header" :title="title" />
    </header>

    <div class="layout-card-body">
      <slot />
    </div>

    <footer v-if="$slots.footer" class="layout-card-footer">
      <slot name="footer" :title="title" />
    </footer>
  </section>
</template>

<script>
export default {
  name: 'LayoutCard',
  props: {
    title: {
      type: String,
      default: ''
    }
  }
}
</script>

<style scoped>
.layout-card {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  overflow: hidden;
}

.layout-card-header,
.layout-card-body,
.layout-card-footer {
  padding: 1.5rem;
}

.layout-card-header {
  border-bottom: 1px solid #eee;
}

.layout-card-footer {
  border-top: 1px solid #eee;
  background: #fafafa;
}
</style>
