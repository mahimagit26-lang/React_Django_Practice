import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
      <h1> Book Website </h1>
      <div>
        <input type='text' placeholder='Book Title...'/>
        <input type='number' placeholder='Release Year'/>
        <button>Add Book</button>
      </div>
    </>
  )
}

export default App
