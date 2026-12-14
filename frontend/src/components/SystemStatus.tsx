
import { useEffect, useState } from 'react'
import { getHealth, type HealthStatus } from '../api/dashboard'

function SystemStatus() {
  const [health, setHealth] = useState<HealthStatus | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    async function checkHealth() {
      try {
        setLoading(true)
        setError(null)

        const data = await getHealth()
        setHealth(data)
      } catch {
        setHealth(null)
        setError('无法连接到 MCC API')
      } finally {
        setLoading(false)
      }
    }

    checkHealth()
  }, [])

  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="flex items-center justify-between">
        <h3 className="font-semibold text-slate-900">后端 API</h3>

        <span
          className={`rounded-full px-3 py-1 text-xs font-medium ${
            loading
              ? 'bg-slate-100 text-slate-500'
              : error
                ? 'bg-red-50 text-red-600'
                : 'bg-green-50 text-green-600'
          }`}
        >
          {loading ? '检查中' : error ? '连接失败' : '运行正常'}
        </span>
      </div>

      {loading ? (
        <p className="mt-4 text-sm text-slate-500">正在检查服务状态...</p>
      ) : error ? (
        <p className="mt-4 text-sm text-red-600">{error}</p>
      ) : (
        <div className="mt-4 space-y-2 text-sm">
          <p className="text-slate-600">
            应用名称：<span className="font-medium text-slate-900">{health?.app}</span>
          </p>
          <p className="text-slate-600">
            运行环境：<span className="font-medium text-slate-900">{health?.environment}</span>
          </p>
          <p className="text-slate-600">
            服务状态：<span className="font-medium text-green-600">{health?.status}</span>
          </p>
        </div>
      )}
    </section>
  )
}

export default SystemStatus
