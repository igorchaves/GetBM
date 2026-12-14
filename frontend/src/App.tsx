import { useEffect, useState } from 'react'
import { Alert, Card, Spin, Typography } from 'antd'

type HealthResponse = {
  application: string
  service: string
  status: string
}

function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const controller = new AbortController()

    async function checkBackend() {
      try {
        const response = await fetch('/api/health', {
          signal: controller.signal,
        })

        if (!response.ok) {
          throw new Error(`HTTP ${response.status}`)
        }

        const data: HealthResponse = await response.json()

        if (data.status !== 'ok') {
          throw new Error('Backend indisponível')
        }

        setHealth(data)
      } catch (err) {
        if (controller.signal.aborted) return

        setError(
          err instanceof Error
            ? err.message
            : 'Erro desconhecido'
        )
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false)
        }
      }
    }

    checkBackend()

    return () => controller.abort()
  }, [])

  return (
    <main style={{ maxWidth: 720, margin: '64px auto', padding: 24 }}>
      <Card>
        <Typography.Title level={2}>
          GetBM 2.0
        </Typography.Title>

        <Typography.Paragraph>
          Validação da integração React + Flask REST
        </Typography.Paragraph>

        {loading && (
          <Spin description="Verificando backend..." />
        )}

        {error && (
          <Alert
            title="Falha na comunicação com o backend"
            description={error}
            type="error"
            showIcon
          />
        )}

        {health && (
          <Alert
            title="Backend conectado com sucesso"
            description={`${health.application} | ${health.service} | ${health.status}`}
            type="success"
            showIcon
          />
        )}
      </Card>
    </main>
  )
}

export default App