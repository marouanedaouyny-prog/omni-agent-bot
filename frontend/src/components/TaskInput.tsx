import React from 'react'

interface TaskInputProps {
  onSubmit: (task: string) => void
  loading?: boolean
}

export const TaskInput: React.FC<TaskInputProps> = ({ onSubmit, loading = false }) => {
  const [input, setInput] = React.useState('')

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (input.trim()) {
      onSubmit(input)
      setInput('')
    }
  }

  return (
    <form onSubmit={handleSubmit} className="task-input">
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Enter task description..."
        disabled={loading}
      />
      <button type="submit" disabled={loading}>
        {loading ? 'Processing...' : 'Submit'}
      </button>
    </form>
  )
}
