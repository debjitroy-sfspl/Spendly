
import {
  LayoutDashboard,
  ArrowLeftRight,
  ChartNoAxesCombined,
  Wallet,
  LogOut,
  Tags,
} from 'lucide-react'

import { NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../../context/AuthContext'

const navigationItems = [
  { label: 'Dashboard', icon: LayoutDashboard },
  { label: 'Transactions', icon: ArrowLeftRight },
  { label: 'Categories', icon: Tags },
  { label: 'Analytics', icon: ChartNoAxesCombined },
  { label: 'Budgets', icon: Wallet },
]

function Sidebar() {
  const navigate = useNavigate()
  const { logout } = useAuth()

  const handleLogout = () => {
    logout()
    navigate('/', { replace: true })
  }

  return (
    <aside className="w-64 min-h-screen border-r border-white/10 bg-[#0b1220] p-6 flex flex-col">
      {/* Brand */}
      <div className="mb-12">
        <h1 className="text-2xl font-bold tracking-tight">
          Spendly<span className="text-cyan-400">.</span>
        </h1>
        <p className="mt-1 text-xs text-slate-500">
          Spend smart. Live better.
        </p>
      </div>

      {/* Navigation */}
      <nav className="flex-1 space-y-2">
        {navigationItems.map((item) => {
          const Icon = item.icon

          const path = item.label === 'Dashboard'
            ? '/dashboard'
            : `/${item.label.toLowerCase()}`

          return (
            <NavLink
              key={item.label}
              to={path}
              end={path === '/dashboard'}
              className={({ isActive }) =>
                `w-full flex items-center gap-3 rounded-xl px-4 py-3 text-sm transition ${
                  isActive
                    ? 'bg-cyan-400/10 text-cyan-400'
                    : 'text-slate-400 hover:bg-white/5 hover:text-white'
                }`
              }
            >
              <Icon size={19} />
              {item.label}
            </NavLink>
          )
        })}
      </nav>

      {/* Logout */}
      <button
        onClick={handleLogout}
        className="flex items-center gap-3 rounded-xl px-4 py-3 text-sm text-slate-400 hover:bg-red-400/10 hover:text-red-400 transition"
      >
        <LogOut size={19} />
        Logout
      </button>
    </aside>
  )
}

export default Sidebar
