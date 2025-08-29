import React, {useState} from 'react'
import api from '../api'

export default function StrategyBuilder(){
  const [audience,setAudience]=useState('Gen Z')
  const [topic,setTopic]=useState('skincare')
  const [goals,setGoals]=useState('engagement,ugc')
  const [plan,setPlan]=useState<any>(null)

  async function generate(e:any){
    e.preventDefault()
    const { data } = await api.post('/strategy', { audience, topic, goals: goals.split(',').map(s=>s.trim()), duration_days: 30 })
    setPlan(data)
  }

  return (
    <div className="card">
      <h3>Strategy Builder</h3>
      <form onSubmit={generate}>
        <input value={audience} onChange={e=>setAudience(e.target.value)} placeholder='Audience' />{' '}
        <input value={topic} onChange={e=>setTopic(e.target.value)} placeholder='Topic' />{' '}
        <input value={goals} onChange={e=>setGoals(e.target.value)} placeholder='Goals (csv)' />{' '}
        <button>Generate</button>
      </form>
      {plan && <pre>{JSON.stringify(plan, null, 2)}</pre>}
    </div>
  )
}
