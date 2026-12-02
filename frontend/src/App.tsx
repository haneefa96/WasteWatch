import { useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api'

export default function App() {
  const [file, setFile] = useState<File | null>(null)
  const [coords, setCoords] = useState<{lat:number; lng:number} | null>(null)
  const [method, setMethod] = useState<'GPS'|'MANUAL'>('GPS')
  const [message, setMessage] = useState('')

  function useDeviceLocation() {
    setMessage('')
    if (!navigator.geolocation) {
      setMessage('Geolocation is not supported. Enter coordinates manually for now.')
      return
    }
    navigator.geolocation.getCurrentPosition(
      p => { setCoords({lat:p.coords.latitude, lng:p.coords.longitude}); setMethod('GPS') },
      () => setMessage('Location permission failed. You can enter coordinates manually.'),
      { enableHighAccuracy: true, timeout: 10000 }
    )
  }

  async function submitReport(e: React.FormEvent) {
    e.preventDefault()
    if (!file || !coords) { setMessage('Choose an image and provide a location first.'); return }
    const body = new FormData()
    body.append('image', file)
    body.append('latitude', String(coords.lat))
    body.append('longitude', String(coords.lng))
    body.append('location_method', method)
    try {
      const response = await fetch(`${API_BASE}/reports`, { method: 'POST', body })
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Report submission failed')
      setMessage(`Report submitted. Reference: ${data.report_id}`)
      setFile(null)
    } catch (err) {
      setMessage(err instanceof Error ? err.message : 'Could not connect to the backend.')
    }
  }

  return <main className="shell">
    <header><p className="eyebrow">MANGALURU · COMMUNITY REPORTING</p><h1>WasteWatch</h1>
      <p>Report visible waste with a photograph and a confirmed location.</p></header>
    <form className="panel" onSubmit={submitReport}>
      <label>Waste photograph<input type="file" accept="image/jpeg,image/png,image/webp" onChange={e => setFile(e.target.files?.[0] || null)} /></label>
      {file && <p className="muted">Selected: {file.name}</p>}
      <button type="button" className="secondary" onClick={useDeviceLocation}>Use my current GPS location</button>
      <label>Latitude<input type="number" step="any" value={coords?.lat ?? ''} onChange={e => {setCoords({lat:Number(e.target.value),lng:coords?.lng ?? 0});setMethod('MANUAL')}} placeholder="e.g. 12.9141" /></label>
      <label>Longitude<input type="number" step="any" value={coords?.lng ?? ''} onChange={e => {setCoords({lat:coords?.lat ?? 0,lng:Number(e.target.value)});setMethod('MANUAL')}} placeholder="e.g. 74.8560" /></label>
      <p className="muted">Location method: {method}. Map-based pin selection will be added in the mapping phase.</p>
      <button type="submit">Submit waste report</button>
      {message && <p role="status" className="notice">{message}</p>}
    </form>
    <footer>Prototype scaffold · AI detection and map view are not configured yet.</footer>
  </main>
}
