import React, {useState} from 'react'
import api from '../api'
import { Bar } from 'react-chartjs-2'
import { Chart as ChartJS, BarElement, CategoryScale, LinearScale, Tooltip, Legend } from 'chart.js'
ChartJS.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend)

export default function CompetitorTracker(){
  const [handles,setHandles]=useState('handle1,handle2')
  const [topic,setTopic]=useState('skincare')
  const [data,setData]=useState<any>(null)

  async function fetchData(e:any){
    e.preventDefault()
    const {data} = await api.get('/competitor', { params: { handles, topic } })
    setData(data)
  }

  const labels = (data?.twitter || []).map((t:any)=>t.id)
  const chartData = { labels, datasets:[{ label:'Likes', data: (data?.twitter||[]).map((t:any)=>t.likes) }]}

  return (
    <div className="card">
      <h3>Competitor Tracker</h3>
      <form onSubmit={fetchData}>
        <input value={handles} onChange={e=>setHandles(e.target.value)} placeholder="comma-separated handles" />{' '}
        <input value={topic} onChange={e=>setTopic(e.target.value)} placeholder="topic" />{' '}
        <button>Run</button>
      </form>
      {data && <div style={{maxWidth:800}}><Bar data={chartData as any} /></div>}
      {data && <pre>{JSON.stringify(data, null, 2)}</pre>}
    </div>
  )
}
