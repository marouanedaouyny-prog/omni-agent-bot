import React, { useEffect } from 'react'
import { useAgent } from '../hooks/useAgent'
import { AgentStatus } from '../components/AgentStatus'

export const Agents: React.FC = () => {
  const { agents, listAgents, loading, error } = useAgent()

  useEffect(() => {
    listAgents()
  }, [listAgents])

  const agentData = agents.map(type => ({
    type,
    status: 'ready',
    tools: ['file_ops', 'shell', 'browser', 'search']
  }))

  return (
    <div className="agents">
      <h2>Agents</h2>
      {error && <div className="error">{error}</div>}
      {loading && <p>Loading...</p>}
      <AgentStatus agents={agentData} />
    </div>
  )
}
