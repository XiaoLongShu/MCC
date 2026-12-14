
import { NavLink } from 'react-router-dom'
import {
  LayoutDashboard,
  Users,
  ShieldCheck,
  Server,
  Landmark,
  Construction,
  Archive,
  ScrollText,
  Blocks,
} from 'lucide-react'

const navigation = [
  { name: '总览', path: '/dashboard', icon: LayoutDashboard },
  { name: '成员管理', path: '/members', icon: Users },
  { name: '权限管理', path: '/permissions', icon: ShieldCheck },
  { name: '服务器管理', path: '/servers', icon: Server },
  { name: '社区治理', path: '/governance', icon: Landmark },
  { name: '建设项目', path: '/projects', icon: Construction },
  { name: '档案中心', path: '/archives', icon: Archive },
  { name: '审计日志', path: '/audit', icon: ScrollText },
]

function Sidebar() {
  return (
    <aside className="flex h-screen w-64 shrink-0 flex-col border-r border-slate-800 bg-slate-950 text-white">
      <div className="flex h-20 items-center gap-3 border-b border-slate-800 px-6">
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-600">
          <Blocks size={22} />
        </div>

        <div>
          <h1 className="text-lg font-bold tracking-wide">MCC</h1>
          <p className="text-xs text-slate-400">我的世界指挥中心</p>
        </div>
      </div>

      <nav className="flex-1 space-y-1 px-3 py-6">
        <p className="mb-3 px-3 text-xs font-semibold tracking-wider text-slate-500">
          工作空间
        </p>

        {navigation.map((item) => {
          const Icon = item.icon

          return (
            <NavLink
              key={item.path}
              to={item.path}
              className={({ isActive }) =>
                `flex w-full items-center gap-3 rounded-lg px-3 py-3 text-sm transition ${
                  isActive
                    ? 'bg-blue-600 text-white'
                    : 'text-slate-400 hover:bg-slate-900 hover:text-white'
                }`
              }
            >
              <Icon size={19} />
              {item.name}
            </NavLink>
          )
        })}
      </nav>

      <div className="border-t border-slate-800 p-4">
        <p className="text-xs text-slate-500">MCC Control Plane</p>
        <p className="mt-1 text-xs text-slate-400">Development Environment</p>
      </div>
    </aside>
  )
}

export default Sidebar
