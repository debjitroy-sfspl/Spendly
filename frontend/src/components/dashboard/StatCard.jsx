
import { ArrowUpRight } from 'lucide-react'

function StatCard({ title, amount, change, icon: Icon }) {
  return (
    <div className="rounded-2xl border border-white/10 bg-[#111a2b] p-5">
      <div className="flex items-center justify-between">
        <p className="text-sm text-slate-400">{title}</p>

        <div className="rounded-xl bg-cyan-400/10 p-2 text-cyan-400">
          <Icon size={20} />
        </div>
      </div>

      <h2 className="mt-5 text-2xl font-bold text-white">
        {amount}
      </h2>

      <div className="mt-3 flex items-center gap-1 text-sm text-emerald-400">
        <ArrowUpRight size={16} />
        <span>{change}</span>
      </div>
    </div>
  )
}

export default StatCard
