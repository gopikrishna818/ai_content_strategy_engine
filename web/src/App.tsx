import React from 'react'
import { Routes, Route, Link, useNavigate } from 'react-router-dom'
import Login from './components/Login'
import Dashboard from './components/Dashboard'
import TrendsExplorer from './components/TrendsExplorer'
import CompetitorTracker from './components/CompetitorTracker'
import StrategyBuilder from './components/StrategyBuilder'

export default function App(){
  const nav = useNavigate()
  function logout(){ localStorage.clear(); nav('/login') }
  return (
    <div className="container">
      <header className="card" style={{display:'flex',justifyContent:'space-between',alignItems:'center'}}>
        <h2>AI Content Strategy Engine</h2>
        <nav style={{display:'flex', gap:12}}>
          <Link to="/">Dashboard</Link>
          <Link to="/trends">Trends</Link>
          <Link to="/competitors">Competitors</Link>
          <Link to="/strategy">Strategy</Link>
          <button onClick={logout}>Logout</button>
        </nav>
      </header>
      <Routes>
        <Route path="/" element={<Dashboard/>} />
        <Route path="/login" element={<Login/>} />
        <Route path="/trends" element={<TrendsExplorer/>} />
        <Route path="/competitors" element={<CompetitorTracker/>} />
        <Route path="/strategy" element={<StrategyBuilder/>} />
      </Routes>
    </div>
  )
}
