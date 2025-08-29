import React, {useState} from 'react'
import api from '../api'
import { useNavigate } from 'react-router-dom'

export default function Login(){
  const [email,setEmail]=useState('test@example.com')
  const [pass,setPass]=useState('password123')
  const nav = useNavigate()

  async function doLogin(e:any){
    e.preventDefault()
    try{ const {data} = await api.post('/auth/login', {email, password: pass}); localStorage.setItem('access_token', data.access_token); localStorage.setItem('refresh_token', data.refresh_token); nav('/') } catch(e){ alert('Login failed') }
  }
  async function doSignup(e:any){
    e.preventDefault()
    try{ const {data} = await api.post('/auth/signup', {email, password: pass}); localStorage.setItem('access_token', data.access_token); localStorage.setItem('refresh_token', data.refresh_token); nav('/') } catch(e){ alert('Signup failed') }
  }

  return (
    <div className="card" style={{maxWidth:420, margin:'40px auto'}}>
      <h3>Login / Signup</h3>
      <form>
        <input value={email} onChange={e=>setEmail(e.target.value)} placeholder='email' style={{width:'100%', marginBottom:8}} />
        <input value={pass} onChange={e=>setPass(e.target.value)} type="password" placeholder='password' style={{width:'100%', marginBottom:8}} />
        <div style={{display:'flex', gap:8}}>
          <button onClick={doLogin}>Login</button>
          <button onClick={doSignup}>Signup</button>
        </div>
      </form>
    </div>
  )
}
