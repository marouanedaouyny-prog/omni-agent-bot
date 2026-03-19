import React from 'react'

interface Task {
  id: string
  description: string
  status: string
  result?: string
}

interface TaskListProps {
  tasks: Task[]
  onCancel?: (taskId: string) => void
}

export const TaskList: React.FC<TaskListProps> = ({ tasks, onCancel }) => {
  return (
    <div className="task-list">
      {tasks.length === 0 ? (
        <p>No tasks yet</p>
      ) : (
        <ul>
          {tasks.map((task) => (
            <li key={task.id} className={`task-item status-${task.status}`}>
              <div className="task-header">
                <strong>{task.description}</strong>
                <span className="status">{task.status}</span>
              </div>
              {task.result && (
                <div className="task-result">
                  <pre>{task.result}</pre>
                </div>
              )}
              {task.status === 'pending' && onCancel && (
                <button onClick={() => onCancel(task.id)}>Cancel</button>
              )}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
