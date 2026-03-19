import React from 'react'
import { useTasks } from '../hooks/useTasks'
import { TaskInput } from '../components/TaskInput'
import { TaskList } from '../components/TaskList'

export const Home: React.FC = () => {
  const { tasks, createTask, cancelTask, loading, error } = useTasks()

  const handleTaskSubmit = async (description: string) => {
    try {
      await createTask(description, 0)
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err)
      console.error('Error creating task:', err)
      // show user-friendly alert and keep the existing error UI
      alert('Failed to submit task: ' + msg)
    }
  }

  return (
    <div className="home redesigned-home" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', minHeight: '80vh', padding: '2rem' }}>
      <div className="omni-card" style={{ background: 'rgba(30,41,59,0.85)', borderRadius: '2rem', boxShadow: '0 8px 32px #00ffe7a0', padding: '2.5rem 2rem', maxWidth: 480, width: '100%', marginBottom: '2rem', textAlign: 'center' }}>
        <h1 style={{ color: '#00ffe7', fontWeight: 900, fontSize: '2.5rem', marginBottom: '0.5rem', textShadow: '0 2px 24px #8f00ff, 0 0px 2px #fff' }}>OmniAgent</h1>
        <p style={{ color: '#e0e0e0', fontSize: '1.1rem', marginBottom: '1.5rem' }}>Multi-Agent AI Automation System</p>
        {error && <div className="error" style={{ color: '#ff005c', marginBottom: '1rem' }}>{error}</div>}
        <label htmlFor="task-input" style={{ fontWeight: 'bold', fontSize: '1.2rem', marginBottom: '0.5rem', display: 'block' }}>
          Enter a new task:
        </label>
        <TaskInput onSubmit={handleTaskSubmit} loading={loading} />
      </div>
      <div className="task-list-area" style={{ width: '100%', maxWidth: 600, background: 'rgba(255,255,255,0.10)', borderRadius: '1.5rem', boxShadow: '0 2px 12px #8f00ff40', padding: '1.5rem', minHeight: 200, maxHeight: 400, overflowY: 'auto' }}>
        <TaskList tasks={tasks || []} onCancel={cancelTask} />
      </div>
    </div>
  )
}
