import axios from 'axios'

const STORAGE_KEY = 'electrolibrary_books'

const defaultBooks = [
  {
    id: 1,
    title: 'Мастер и Маргарита',
    author: 'Михаил Булгаков',
    description: 'Роман о любви, свободе, творчестве и необычных событиях в Москве.',
    publisher: 'Эксмо',
    pages: 480,
    cover_url: 'https://covers.openlibrary.org/b/isbn/9785170878848-L.jpg',
    isbn: '978-5-17-087884-8',
    language: 'ru'
  },
  {
    id: 2,
    title: 'Преступление и наказание',
    author: 'Федор Достоевский',
    description: 'Классический роман о выборе, вине и внутренней борьбе человека.',
    publisher: 'АСТ',
    pages: 672,
    cover_url: 'https://covers.openlibrary.org/b/isbn/9785171123949-L.jpg',
    isbn: '978-5-17-112394-9',
    language: 'ru'
  },
  {
    id: 3,
    title: '1984',
    author: 'George Orwell',
    description: 'Антиутопия о мире тотального контроля и борьбе за личную свободу.',
    publisher: 'Питер',
    pages: 328,
    cover_url: 'https://covers.openlibrary.org/b/isbn/9780451524935-L.jpg',
    isbn: '978-0-451-52493-5',
    language: 'en'
  }
]

function loadLocalBooks() {
  const savedBooks = localStorage.getItem(STORAGE_KEY)

  if (!savedBooks) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(defaultBooks))
    return defaultBooks
  }

  try {
    const books = JSON.parse(savedBooks)

    if (!Array.isArray(books) || books.length === 0) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(defaultBooks))
      return defaultBooks
    }

    return books
  } catch (error) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(defaultBooks))
    return defaultBooks
  }
}

function saveLocalBooks(books) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(books))
}

function createLocalResponse(data) {
  return Promise.resolve({ data })
}

const api = axios.create({
  baseURL: '/api',
  timeout: 5000,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const bookAPI = {
  // GET - получить все книги
  async getBooks() {
    try {
      return await api.get('/books')
    } catch (error) {
      return createLocalResponse(loadLocalBooks())
    }
  },
  
  // GET - получить книгу по ID
  async getBook(id) {
    try {
      return await api.get(`/books/${id}`)
    } catch (error) {
      const book = loadLocalBooks().find((item) => item.id === Number(id))

      if (!book) {
        throw error
      }

      return createLocalResponse(book)
    }
  },
  
  // POST - создать новую книгу
  async createBook(bookData) {
    try {
      return await api.post('/books', bookData)
    } catch (error) {
      const books = loadLocalBooks()
      const newBook = {
        id: Math.max(...books.map((book) => book.id), 0) + 1,
        ...bookData,
        cover_url: '',
        isbn: '',
        language: 'ru',
        created_at: new Date().toISOString()
      }

      books.push(newBook)
      saveLocalBooks(books)

      return createLocalResponse(newBook)
    }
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
