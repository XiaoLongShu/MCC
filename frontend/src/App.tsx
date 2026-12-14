
import { Navigate, Route, Routes, useLocation } from 'react-router-dom'
import Sidebar from './components/Sidebar'
import Dashboard from './pages/Dashboard'

const pages: Record<string, { title: string; description: string }> = {
  '/dashboard': {
    title: '总览',
    description: '社区运行与管理中心',
  },
  '/members': {
    title: '成员管理',
    description: '管理社区成员及其 Minecraft 身份',
  },
  '/permissions': {
    title: '权限管理',
    description: '管理系统角色、权限与授权范围',
  },
  '/servers': {
    title: '服务器管理',
    description: '管理 Minecraft 服务器及运行状态',
  },
  '/governance': {
    title: '社区治理',
    description: '记录社区议案、决议与治理规则',
  },
  '/projects': {
    title: '建设项目',
    description: '管理社区建设项目与进度',
  },
  '/archives': {
    title: '档案中心',
    description: '管理建筑、结构及相关档案',
  },
  '/audit': {
    title: '审计日志',
    description: '查看系统操作记录与审计事件',
  },
}

function PagePlaceholder() {
  const location = useLocation()
  const page = pages[location.pathname]

  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-8 shadow-sm">
      <h3 className="text-lg font-semibold text-slate-900">
        {page?.title}
      </h3>

      <p className="mt-2 text-sm text-slate-500">
        {page?.description}
      </p>

      <div className="mt-8 rounded-xl border border-dashed border-slate-300 bg-slate-50 p-8 text-center">
        <p className="text-sm font-medium text-slate-600">
          模块已建立
        </p>
        <p className="mt-2 text-sm text-slate-400">
          功能正在开发中，等待后端数据接入。
        </p>
      </div>
    </div>
  )
}

function App() {
  const location = useLocation()
  const currentPage = pages[location.pathname]

  return (
    <div className="flex min-h-screen bg-slate-100">
      <Sidebar />

      <main className="min-w-0 flex-1">
        <header className="flex h-20 items-center justify-between border-b border-slate-200 bg-white px-8">
          <div>
            <h2 className="text-xl font-semibold text-slate-900">
              {currentPage?.title ?? 'MCC'}
            </h2>
            <p className="mt-1 text-sm text-slate-500">
              {currentPage?.description ?? 'Minecraft Command Center'}
            </p>
          </div>

          <div className="text-sm text-slate-500">
            MCC Development
          </div>
        </header>

        <div className="p-8">
          <Routes>
            <Route path="/" element={<Navigate to="/dashboard" replace />} />

            {Object.keys(pages).map((path) => (
  <Route
    key={path}
    path={path}
    element={
      path === '/dashboard' ? <Dashboard /> : <PagePlaceholder />
    }
  />
))}

            <Route
              path="*"
              element={
                <div className="rounded-xl bg-white p-8 text-slate-600">
                  页面不存在
                </div>
              }
            />
          </Routes>
        </div>
      </main>
    </div>
  )
}

export default App
