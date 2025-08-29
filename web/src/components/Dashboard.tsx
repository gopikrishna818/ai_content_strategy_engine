import React, {useEffect, useState} from 'react'
import api from '../api'
import TrendSparkline from './charts/TrendSparkline'

export default function Dashboard(){
  const [data,setData] = useState<any>(null)
  useEffect(()=>{ api.get('/dashboard').then(r=> setData(r.data)) },[])
  return (
    <div className="grid" style={{display:'grid',gridTemplateColumns:'repeat(12,1fr)',gap:16}}>
      <div className="card" style={{gridColumn:'span 6'}}>
        <h3>KPIs</h3>
        <pre>{JSON.stringify(data?.kpis || {}, null, 2)}</pre>
      </div>
      <div className="card" style={{gridColumn:'span 6'}}>
        <h3>Google Trends - Skincare</h3>
        {data?.trends?.series ? <TrendSparkline data={data.trends.series} /> : 'Loading...'}
      </div>
    </div>
  )
}
