import { useState, useCallback, useEffect } from 'react'
import { apiClient } from './useAPI'

interface Task {
  id: string
  description: string
  status: string
  result?: string
}

export const useTasks = () => {
  const [tasks, setTasks] = useState<Task[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const listTasks = useCallback(async () => {
    try {
      setLoading(true)
      const result = await apiClient.listTasks()
      setTasks(result)
      setError(null)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error')
    } finally {
      setLoading(false)
    }
  }, [])

  const createTask = useCallback(async (description: string, priority: number = 0) => {
    try {
      setLoading(true)
      console.debug('Creating task:', description, 'priority:', priority)
      const task = await apiClient.createTask(description, priority)
      setTasks([...tasks, task])
      setError(null)
      return task
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Unknown error'
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [tasks])

  const cancelTask = useCallback(async (taskId: string) => {
    try {
      await apiClient.cancelTask(taskId)
      setTasks(tasks.filter(t => t.id !== taskId))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error')
    }
  }, [tasks])

  useEffect(() => {
    listTasks()
  }, [listTasks])

  return { tasks, createTask, cancelTask, listTasks, loading, error }
}
