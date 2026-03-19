import React from 'react'
import { useTasks } from '../hooks/useTasks'
import { TaskList } from '../components/TaskList'

export const History: React.FC = () => {
  const { tasks } = useTasks()

  const completedTasks = tasks.filter(t => t.status === 'completed')
  const failedTasks = tasks.filter(t => t.status === 'failed')

  return (
    <div className="history">
      <h2>Task History</h2>
      
      <h3>Completed ({completedTasks.length})</h3>
      <TaskList tasks={completedTasks} />
      
      <h3>Failed ({failedTasks.length})</h3>
      <TaskList tasks={failedTasks} />
    </div>
  )
}
