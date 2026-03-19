import { useState, useCallback } from 'react'
import { apiClient } from './useAPI'

interface Task {
  id: string
  description: string
  status: string
  result?: string
}

export const useAgent = () => {
  const [agents, setAgents] = useState<string[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const listAgents = useCallback(async () => {
    try {
      setLoading(true)
      const result = await apiClient.listAgents()
      setAgents(result)
      setError(null)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error')
    } finally {
      setLoading(false)
    }
  }, [])

  const executeAgent = useCallback(async (agentType: string, task: string) => {
    try {
      setLoading(true)
      const result = await apiClient.executeAgent(agentType, task)
      setError(null)
      return result
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Unknown error'
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  return { agents, listAgents, executeAgent, loading, error }
}
