import { useState } from 'react'

export default function SearchForm({ onSearch, loading }) {
  const [keyword, setKeyword] = useState('')
  const [question, setQuestion] = useState('')

  const handleSubmit = (event) => {
    event.preventDefault()
    if (!keyword.trim() || !question.trim()) {
      return
    }

    onSearch({
      keyword: keyword.trim(),
      question: question.trim()
    })
  }

  return (
    <form className="search-form" onSubmit={handleSubmit}>
      <div className="form-grid">
        <label className="form-group">
          <span>Research keyword</span>
          <input
            type="text"
            placeholder="machine learning, polymers, rubber technology"
            value={keyword}
            onChange={(event) => setKeyword(event.target.value)}
          />
        </label>

        <label className="form-group">
          <span>Question</span>
          <textarea
            rows="5"
            placeholder="Ask a question from the retrieved papers"
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
          />
        </label>
      </div>

      <button type="submit" disabled={loading || !keyword.trim() || !question.trim()}>
        {loading ? 'Processing...' : 'Search papers'}
      </button>
    </form>
  )
}
