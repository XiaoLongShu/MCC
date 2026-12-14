
import { Activity, Server, Users, ClipboardList } from 'lucide-react'
import SystemStatus from '../components/SystemStatus'

function Dashboard() {
  return (
    <div className="space-y-6">
      <div>
        <h3 className="text-lg font-semibold text-slate-900">
          欢迎使用 MCC
        </h3>
        <p className="mt-1 text-sm text-slate-500">
          这里是摸鱼小分队的社区管理与运行中心。
        </p>
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2 xl:grid-cols-4">
        {[
          { title: '成员管理', icon: Users, description: '等待数据接入' },
          { title: '服务器管理', icon: Server, description: '等待数据接入' },
          { title: '社区活动', icon: Activity, description: '等待数据接入' },
          { title: '待处理事项', icon: ClipboardList, description: '等待数据接入' },
        ].map((item) => {
          const Icon = item.icon

          return (
            <div
              key={item.title}
              className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
            >
              <div className="flex items-center justify-between">
                <p className="text-sm font-medium text-slate-600">
                  {item.title}
                </p>
                <Icon size={20} className="text-slate-400" />
              </div>

              <p className="mt-4 text-sm text-slate-400">
                {item.description}
              </p>
            </div>
          )
        })}
      </div>

      <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">
        <SystemStatus />

        <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <h3 className="font-semibold text-slate-900">近期活动</h3>
          <p className="mt-4 text-sm text-slate-400">
            暂无已接入的活动数据。
          </p>
        </section>
      </div>
    </div>
  )
}

export default Dashboard
