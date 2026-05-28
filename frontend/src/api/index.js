import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 5000,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const bookAPI = {
  // GET - получить все книги
  getBooks() {
    return api.get('/books')
  },
  
  // GET - получить книгу по ID
  getBook(id) {
    return api.get(`/books/${id}`)
  },
  
  // POST - создать новую книгу
  createBook(bookData) {
    return api.post('/books', bookData)
  },
  
  // PUT - обновить книгу
  updateBook(id, bookData) {
    return api.put(`/books/${id}`, bookData)
  },
  
  // DELETE - удалить книгу
  deleteBook(id) {
    return api.delete(`/books/${id}`)
  }
}

export default api