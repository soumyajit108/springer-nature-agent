import { useState } from 'react'
import Header from './components/Header.jsx'
import Loader from './components/Loader.jsx'
import Results from './components/Results.jsx'
import SearchForm from './components/SearchForm.jsx'
import { searchResearchPapers } from './services/api.js'

export default function App() {
  const [loading, setLoading] = useState(false)
  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  const handleSearch = async (payload) => {
    try {
      setLoading(true)
      setError('')
      setData(null)
      const response = await searchResearchPapers(payload)
      setData(response)
    } catch (err) {
      const message = err.response?.data?.detail || 'Backend connection failed'
      setError(message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="app-shell">
      <Header />
      <SearchForm onSearch={handleSearch} loading={loading} />
      {loading && <Loader />}
      {error && <div className="error-box">{error}</div>}
      <Results data={data} />
    </main>
  )
}
