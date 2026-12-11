import { useState } from 'react'
import './App.css'

// Your FastAPI back end. Start it with: uvicorn main:app --reload
const API_URL = 'http://127.0.0.1:8000/cover-letter'

function App() {
  const [cv, setCv] = useState('')
  const [jobPost, setJobPost] = useState('')
  const [letter, setLetter] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [copied, setCopied] = useState(false)

  async function writeLetter(event) {
    event.preventDefault() // stop the form from reloading the page
    setLoading(true)
    setError('')
    setLetter('')
    setCopied(false)

    try {
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ cv: cv, job_post: jobPost }), // the names the back end expects
      })
      if (!response.ok) {
        throw new Error(`The back end answered with error ${response.status}.`)
      }
      const data = await response.json()
      setLetter(data.cover_letter)
    } catch (err) {
      // fetch throws a TypeError when it can't reach the back end at all (server off, or CORS)
      setError(
        err instanceof TypeError
          ? "Can't reach the back end at 127.0.0.1:8000. Check that it's running, and look in the console (F12) for details."
          : err.message,
      )
    } finally {
      setLoading(false)
    }
  }

  async function copyLetter() {
    try {
      await navigator.clipboard.writeText(letter)
      setCopied(true)
    } catch {
      setError("Copying didn't work. Select the letter and press Ctrl+C.")
    }
  }

  const canWrite = cv.trim() !== '' && jobPost.trim() !== '' && !loading

  return (
    <main className="page">
      <header className="intro">
        <h1>Cover Letter Writer</h1>
        <p>
          Paste your CV and a job post. You get a letter for that job, written
          only from the facts in your CV.
        </p>
      </header>

      <div className="workspace">
        <form className="material" onSubmit={writeLetter}>
          <label htmlFor="cv">Your CV</label>
          <textarea
            id="cv"
            value={cv}
            onChange={(e) => setCv(e.target.value)}
            placeholder="Paste your CV here"
          />

          <label htmlFor="job">The job post</label>
          <textarea
            id="job"
            value={jobPost}
            onChange={(e) => setJobPost(e.target.value)}
            placeholder="Paste the job post here"
          />

          <button type="submit" disabled={!canWrite}>
            {loading ? 'Writing...' : 'Write my cover letter'}
          </button>
          {error && (
            <p className="error" role="alert">
              {error}
            </p>
          )}
        </form>

        <div className="result">
          <section className="sheet" aria-live="polite">
            {letter ? (
              <p className="letter">{letter}</p>
            ) : (
              <p className="sheet-note">
                {loading
                  ? 'Writing your letter. This takes about 15 seconds.'
                  : 'Your letter will appear here.'}
              </p>
            )}
          </section>
          {letter && (
            <button type="button" className="copy" onClick={copyLetter}>
              {copied ? 'Copied' : 'Copy letter'}
            </button>
          )}
        </div>
      </div>
    </main>
  )
}

export default App
