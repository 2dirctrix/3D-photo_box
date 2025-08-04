import axios from 'axios'

// const API_BASE_URL = import.meta.env.VITE_API_BASE_URL
const VITE_API_BASE_URL = '/api/v0'
// const API_BASE_URL = process.env.VITE_API_BASE_URL; // Vue CLI

const instance = axios.create({
  baseURL: VITE_API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export default instance
