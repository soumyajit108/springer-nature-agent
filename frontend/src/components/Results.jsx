export default function Results({ data }) {
  if (!data) {
    return null
  }

  return (
    <section className="results-container">
      <article className="answer-section">
        <p className="section-label">Final AI answer</p>
        <p>{data.answer}</p>
      </article>

      <section className="papers-section">
        <div className="section-heading">
          <p className="section-label">Retrieved papers</p>
          <span>{data.papers?.length || 0} sources</span>
        </div>

        <div className="paper-list">
          {data.papers?.map((paper, index) => (
            <article key={`${paper.doi}-${index}`} className="paper-card">
              <h2>{paper.title}</h2>
              <dl>
                <div>
                  <dt>Journal</dt>
                  <dd>{paper.journal}</dd>
                </div>
                <div>
                  <dt>Publisher</dt>
                  <dd>{paper.publisher}</dd>
                </div>
                <div>
                  <dt>DOI</dt>
                  <dd>{paper.doi}</dd>
                </div>
              </dl>
            </article>
          ))}
        </div>
      </section>

      <section className="context-section">
        <p className="section-label">Retrieved context</p>
        <pre className="context-box">{data.context}</pre>
      </section>
    </section>
  )
}
