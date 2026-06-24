import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('../views/Home.vue')
  },
  {
    path: '/books',
    component: () => import('../views/BooksLayout.vue'),
    children: [
      {
        path: '',
        name: 'books',
        component: () => import('../views/Books.vue')
      },
      {
        path: 'new',
        name: 'book-new',
        component: () => import('../views/BookNew.vue')
      },
      {
        path: ':id/edit',
        name: 'book-edit',
        component: () => import('../views/BookEdit.vue')
      },
      {
        path: ':id',
        name: 'book-detail',
        component: () => import('../views/BookDetail.vue')
      }
    ]
  },
  {
    path: '/about',
    name: 'about',
    component: () => import('../views/About.vue')
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: () => import('../views/NotFound.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
