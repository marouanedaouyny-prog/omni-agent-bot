import { useState, useCallback, useEffect } from 'react'

interface WSMessage {
  type: string
  [key: string]: any
}

export const useWebSocket = (url: string) => {
  const [isConnected, setIsConnected] = useState(false)
  const [messages, setMessages] = useState<WSMessage[]>([])
  const [error, setError] = useState<string | null>(null)
  const [ws, setWs] = useState<WebSocket | null>(null)

  useEffect(() => {
    try {
      const wsURL = `ws://${window.location.host}${url}`
      const websocket = new WebSocket(wsURL)

      websocket.onopen = () => {
        setIsConnected(true)
        setError(null)
      }

      websocket.onmessage = (event) => {
        const message = JSON.parse(event.data)
        setMessages((prev) => [...prev, message])
      }

      websocket.onerror = (event) => {
        setError('WebSocket error occurred')
        setIsConnected(false)
      }

      websocket.onclose = () => {
        setIsConnected(false)
      }

      setWs(websocket)

      return () => {
        websocket.close()
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error')
    }
  }, [url])

  const send = useCallback((data: any) => {
    if (ws && isConnected) {
      ws.send(JSON.stringify(data))
    }
  }, [ws, isConnected])

  const sendPing = useCallback(() => {
    if (ws && isConnected) {
      ws.send('ping')
    }
  }, [ws, isConnected])

  return {
    isConnected,
    messages,
    error,
    send,
    sendPing
  }
}
