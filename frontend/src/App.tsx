import { useEffect, useState } from 'react'
import { Alert, Card, Spin, Typography } from 'antd'

type DevelopmentProject = {
  id: string
  role: 'PO' | 'BA'
}

type DevelopmentContext = {
  user: {
    id: string
    name: string
  }
  projects: DevelopmentProject[]
  default_project_id: string
}

function App() {
  const [context, setContext] = useState<DevelopmentContext | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const controller = new AbortController()

    async function loadContext() {
      try {
        const response = await fetch('/api/dev/context', {
          signal: controller.signal,
        })

        if (!response.ok) {
          throw new Error(
            response.status === 403
              ? 'Contexto de desenvolvimento indisponível.'
              : `Falha ao carregar contexto: HTTP ${response.status}`
          )
        }

        const data: DevelopmentContext = await response.json()

        if (
          !data.user?.id ||
          !data.user?.name ||
          !Array.isArray(data.projects) ||
          !data.projects.length ||
          !data.projects.every(
            (project) =>
              typeof project.id === 'string' &&
              project.id.trim() !== '' &&
              (project.role === 'PO' || project.role === 'BA')
          ) ||
          !data.projects.some(
            (project) => project.id === data.default_project_id
          )
        ) {
          throw new Error('Contexto recebido é inválido.')
        }

        if (!controller.signal.aborted) {
          setContext(data)
        }
      } catch (err) {
        if (controller.signal.aborted) return

        setError(
          err instanceof Error
            ? err.message
            : 'Erro desconhecido.'
        )
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false)
        }
      }
    }

    loadContext()

    return () => controller.abort()
  }, [])

  return (
    <main style={{ maxWidth: 720, margin: '64px auto', padding: 24 }}>
      <Card>
        <Typography.Title level={2}>
          GetBM 2.0
        </Typography.Title>

        <Typography.Paragraph>
          DEV-US-001 | Contexto controlado de desenvolvimento
        </Typography.Paragraph>

        {loading && (
          <Spin description="Carregando contexto..." />
        )}

        {error && (
          <Alert
            title="Contexto indisponível"
            description={error}
            type="error"
            showIcon
          />
        )}

        {context && !loading && !error && (
          <>
            <Alert
              title="Contexto carregado com sucesso"
              type="success"
              showIcon
            />

            <Typography.Title level={4} style={{ marginTop: 24 }}>
              Usuário
            </Typography.Title>

            <Typography.Paragraph>
              {context.user.name} ({context.user.id})
            </Typography.Paragraph>

            <Typography.Title level={4}>
              Projetos permitidos
            </Typography.Title>

            {context.projects.map((project) => (
              <Typography.Paragraph key={project.id}>
                {project.id} | Papel: {project.role}
              </Typography.Paragraph>
            ))}

            <Typography.Title level={4}>
              Projeto padrão
            </Typography.Title>

            <Typography.Paragraph>
              {context.default_project_id}
            </Typography.Paragraph>
          </>
        )}
      </Card>
    </main>
  )
}

export default App