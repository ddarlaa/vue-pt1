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
    language: 'ru',
    year: 1967,
    category: '16+',
    status: 'available',
    favorite: true,
    reserved: false,
    themes: ['классика', 'мистика'],
    created_at: '2024-01-18T10:00:00'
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
    language: 'ru',
    year: 1866,
    category: '16+',
    status: 'available',
    favorite: false,
    reserved: false,
    themes: ['классика', 'психология'],
    created_at: '2024-01-16T10:00:00'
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
    language: 'en',
    year: 1949,
    category: '16+',
    status: 'borrowed',
    favorite: false,
    reserved: true,
    themes: ['антиутопия', 'политика'],
    created_at: '2024-01-17T10:00:00'
  }
]

function normalizeBook(book) {
  return {
    id: book.id,
    title: book.title || '',
    author: book.author || '',
    description: book.description || '',
    publisher: book.publisher || '',
    pages: book.pages || null,
    cover_url: book.cover_url || '',
    isbn: book.isbn || '',
    language: book.language || 'ru',
    year: book.year || null,
    category: book.category || '16+',
    status: book.status || 'available',
    favorite: Boolean(book.favorite),
    reserved: Boolean(book.reserved),
    themes: Array.isArray(book.themes)
      ? book.themes
      : String(book.themes || '').split(',').map((theme) => theme.trim()).filter(Boolean),
    created_at: book.created_at || new Date().toISOString()
  }
}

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

    return books.map(normalizeBook)
  } catch (error) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(defaultBooks))
    return defaultBooks
  }
}

function saveLocalBooks(books) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(books.map(normalizeBook)))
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
  async getBooks() {
    try {
      const response = await api.get('/books')
      return createLocalResponse(response.data.map(normalizeBook))
    } catch (error) {
      return createLocalResponse(loadLocalBooks())
    }
  },

  async getBook(id) {
    try {
      const response = await api.get(`/books/${id}`)
      return createLocalResponse(normalizeBook(response.data))
    } catch (error) {
      const book = loadLocalBooks().find((item) => item.id === Number(id))

      if (!book) {
        throw error
      }

      return createLocalResponse(book)
    }
  },

  async createBook(bookData) {
    const payload = normalizeBook({
      ...bookData,
      id: undefined,
      created_at: new Date().toISOString()
    })

    try {
      const response = await api.post('/books', payload)
      return createLocalResponse(normalizeBook(response.data))
    } catch (error) {
      const books = loadLocalBooks()
      const newBook = {
        ...payload,
        id: Math.max(...books.map((book) => book.id), 0) + 1
      }

      books.push(newBook)
      saveLocalBooks(books)

      return createLocalResponse(newBook)
    }
  },

  async updateBook(id, bookData) {
    const payload = normalizeBook({
      ...bookData,
      id: Number(id)
    })

    try {
      const response = await api.put(`/books/${id}`, payload)
      return createLocalResponse(normalizeBook(response.data))
    } catch (error) {
      const books = loadLocalBooks()
      const index = books.findIndex((book) => book.id === Number(id))

      if (index === -1) {
        throw error
      }

      books[index] = {
        ...books[index],
        ...payload,
        id: Number(id),
        created_at: books[index].created_at
      }

      saveLocalBooks(books)
      return createLocalResponse(books[index])
    }
  },

  async deleteBook(id) {
    try {
      return await api.delete(`/books/${id}`)
    } catch (error) {
      const books = loadLocalBooks()
      const nextBooks = books.filter((book) => book.id !== Number(id))

      if (nextBooks.length === books.length) {
        throw error
      }

      saveLocalBooks(nextBooks)
      return createLocalResponse({ deleted: true, id: Number(id) })
    }
  }
}

export default api
