import React, { useState } from 'react'
import './App.css'
import { Home } from './pages/Home'
import { History } from './pages/History'
import { Agents } from './pages/Agents'
import { Settings } from './pages/Settings'

type Page = 'home' | 'history' | 'agents' | 'settings'

function App() {
  const [currentPage, setCurrentPage] = useState<Page>('home')

  const renderPage = () => {
    switch (currentPage) {
      case 'home':
        return <Home />
      case 'history':
        return <History />
      case 'agents':
        return <Agents />
      case 'settings':
        return <Settings />
      default:
        return <Home />
    }
  }

  return (
    <div className="app">
      <nav className="navbar">
        <div className="nav-brand">🤖 OmniAgent</div>
        <ul className="nav-menu">
          <li>
            <button
              className={currentPage === 'home' ? 'active' : ''}
              onClick={() => setCurrentPage('home')}
            >
              Home
            </button>
          </li>
          <li>
            <button
              className={currentPage === 'history' ? 'active' : ''}
              onClick={() => setCurrentPage('history')}
            >
              History
            </button>
          </li>
          <li>
            <button
              className={currentPage === 'agents' ? 'active' : ''}
              onClick={() => setCurrentPage('agents')}
            >
              Agents
            </button>
          </li>
          <li>
            <button
              className={currentPage === 'settings' ? 'active' : ''}
              onClick={() => setCurrentPage('settings')}
            >
              Settings
            </button>
          </li>
        </ul>
      </nav>

      <main className="main-content">
        {renderPage()}
      </main>

      <footer className="footer">
        <p>OmniAgent © 2025 | Multi-Agent AI Automation</p>
      </footer>
    </div>
  )
}

export default App
