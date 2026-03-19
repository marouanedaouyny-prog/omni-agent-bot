import axios, { AxiosInstance } from 'axios'

interface Task {
  id: string
  description: string
  status: string
  result?: string
}

interface Agent {
  type: string
  status: string
  tools: string[]
}

export class APIClient {
  private client: AxiosInstance

  constructor(baseURL = '/api') {
    // Allow overriding API URL via localStorage (Settings) at runtime
    const stored = typeof window !== 'undefined' ? localStorage.getItem('omniagent_settings') : null
    let resolvedBase = baseURL
    try {
      if (stored) {
        const parsed = JSON.parse(stored)
        if (parsed && parsed.apiUrl) resolvedBase = parsed.apiUrl
      }
    } catch (e) {
      // ignore
    }

    this.client = axios.create({
      baseURL: resolvedBase,
      headers: {
        'Content-Type': 'application/json'
      },
      timeout: 10000
    })

    // Response interceptor to normalize errors
    this.client.interceptors.response.use(
      (res) => res,
      (err) => {
        // Build a friendlier error message
        const msgParts: string[] = []
        if (!err.response) {
          msgParts.push('Network Error: could not reach the API')
        } else {
          msgParts.push(`HTTP ${err.response.status}`)
          if (err.response.data) {
            try {
              const d = typeof err.response.data === 'string' ? JSON.parse(err.response.data) : err.response.data
              if (d.detail) msgParts.push(String(d.detail))
              else if (d.message) msgParts.push(String(d.message))
            } catch (e) {
              // not JSON
              msgParts.push(String(err.response.data))
            }
          }
        }
        const enhanced = new Error(msgParts.join(' - '))
        return Promise.reject(enhanced)
      }
    )
  }

  // Task Operations
  async createTask(description: string, priority: number = 0): Promise<Task> {
    const response = await this.client.post('/tasks', { description, priority })
    return response.data
  }

  async getTask(taskId: string): Promise<Task> {
    const response = await this.client.get(`/tasks/${taskId}`)
    return response.data
  }

  async listTasks(): Promise<Task[]> {
    const response = await this.client.get('/tasks')
    return response.data
  }

  async cancelTask(taskId: string): Promise<void> {
    await this.client.post(`/tasks/${taskId}/cancel`)
  }

  // Agent Operations
  async listAgents(): Promise<string[]> {
    const response = await this.client.get('/agents')
    return response.data.agents
  }

  async executeAgent(agentType: string, task: string): Promise<any> {
    const response = await this.client.post(`/agents/${agentType}/execute`, { task })
    return response.data
  }

  async getAgentStatus(agentType: string): Promise<Agent> {
    const response = await this.client.get(`/agents/${agentType}/status`)
    return response.data
  }
}

export const apiClient = new APIClient()
