
import { useEffect, useState } from 'react'
import api from '../../api/axios'

const colors = [
  'bg-cyan-400',
  'bg-violet-400',
  'bg-pink-400',
  'bg-rose-400',
  'bg-emerald-400',
  'bg-amber-400',
]

function BudgetOverview({ refreshTrigger }) {
  const [budgets, setBudgets] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchBudgets = async () => {
      try {
        const response = await api.get('/dashboard/budget-overview')
        setBudgets(
          response.data.map((budget, index) => ({
            ...budget,
            spent: Number(budget.spent),
            limit: Number(budget.limit),
            color: colors[index % colors.length],
          }))
        )
      } catch (error) {
        console.error('Failed to fetch budget overview:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchBudgets()
  }, [refreshTrigger])

  return (
    <div className="rounded-2xl border border-white/10 bg-[#111a2b] p-6">
      <h2 className="text-lg font-semibold text-white">
        Monthly Budgets
      </h2>

      <p className="mt-1 text-sm text-slate-400">
        Track your spending against your limits
      </p>

      {loading ? (
        <p className="mt-6 text-sm text-slate-400">
          Loading budgets...
        </p>
      ) : budgets.length === 0 ? (
        <p className="mt-6 text-sm text-slate-400">
          No budgets set for this month yet.
        </p>
      ) : (
        <div className="mt-6 space-y-6">
          {budgets.map((budget) => {
            const percentage = (budget.spent / budget.limit) * 100
            const isOverBudget = percentage > 100

            return (
              <div key={budget.category}>
                <div className="mb-2 flex items-center justify-between gap-3">
                  <span className="text-sm font-medium text-slate-200">
                    {budget.category}
                  </span>

                  <span className={`text-sm font-medium ${
                    isOverBudget ? 'text-rose-400' : 'text-slate-400'
                  }`}>
                    ₹{budget.spent.toLocaleString('en-IN')} / ₹
                    {budget.limit.toLocaleString('en-IN')}
                  </span>
                </div>

                <div className="h-2 overflow-hidden rounded-full bg-white/10">
                  <div
                    className={`h-full rounded-full ${
                      isOverBudget ? 'bg-rose-400' : budget.color
                    }`}
                    style={{ width: `${Math.min(percentage, 100)}%` }}
                  />
                </div>

                <p className={`mt-2 text-xs ${
                  isOverBudget ? 'text-rose-400' : 'text-slate-500'
                }`}>
                  {isOverBudget
                    ? `₹${(budget.spent - budget.limit).toLocaleString('en-IN')} over budget`
                    : `₹${(budget.limit - budget.spent).toLocaleString('en-IN')} remaining`}
                </p>
              </div>
            )
          })}
        </div>
      )}
    </div>
  )
}

export default BudgetOverview
