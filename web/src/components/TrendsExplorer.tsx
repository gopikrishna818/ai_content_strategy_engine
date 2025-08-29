import React, {useState} from 'react'
import api from '../api'
import TrendSparkline from './charts/TrendSparkline'

export default function TrendsExplorer(){
  const [keyword,setKeyword]=useState('skincare')
  const [resp,setResp]=useState<any>(null)

  async function fetchTrends(e:any){
    e.preventDefault()
    const { data } = await api.get('/trends/google', { params: { keyword } })
    setResp(data)
  }

  return (
    <div className="card">
      <h3>Trends Explorer</h3>
      <form onSubmit={fetchTrends}>
        <input value={keyword} onChange={e=>setKeyword(e.target.value)} /> <button>Fetch</button>
      </form>
      {resp?.series && <TrendSparkline data={resp.series} />}
      {resp?.related && <ul>{resp.related.map((r:any)=><li key={r.query}>{r.query} - {r.value}</li>)}</ul>}
    </div>
  )
}
