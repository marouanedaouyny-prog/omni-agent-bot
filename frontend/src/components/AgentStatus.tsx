import React from 'react'

interface Agent {
  type: string
  status: string
  tools: string[]
}

interface AgentStatusProps {
  agents: Agent[]
}

export const AgentStatus: React.FC<AgentStatusProps> = ({ agents }) => {
  return (
    <div className="agent-status">
      <h3>Agents Status</h3>
      {agents.map((agent) => (
        <div key={agent.type} className={`agent-card status-${agent.status}`}>
          <h4>{agent.type}</h4>
          <p>Status: <strong>{agent.status}</strong></p>
          <p>Tools: {agent.tools.join(', ')}</p>
        </div>
      ))}
    </div>
  )
}
