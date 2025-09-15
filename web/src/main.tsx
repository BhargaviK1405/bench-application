import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'

const Home = () => (
  <div style={{ padding: 24 }}>
    <h1>AJA Bench</h1>
    <p>Welcome to the MVP.</p>
    <nav>
      <Link to="/vendor">Vendor</Link> |{' '}
      <Link to="/company">Company</Link> |{' '}
      <Link to="/freelancer">Freelancer</Link>
    </nav>
  </div>
)

const Page = ({ title }: { title: string }) => (
  <div style={{ padding: 24 }}>
    <h2>{title}</h2>
    <p>Placeholder page</p>
    <a href="http://localhost:8000/healthz" target="_blank">API health</a>
  </div>
)

createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/vendor" element={<Page title="Vendor" />} />
        <Route path="/company" element={<Page title="Company" />} />
        <Route path="/freelancer" element={<Page title="Freelancer" />} />
      </Routes>
    </BrowserRouter>
  </React.StrictMode>
)


