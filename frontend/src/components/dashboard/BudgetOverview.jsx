
const budgets = [
  {
    category: 'Food & Groceries',
    spent: 4500,
    limit: 6000,
    color: 'bg-cyan-400',
  },
  {
    category: 'Transportation',
    spent: 2500,
    limit: 3000,
    color: 'bg-violet-400',
  },
  {
    category: 'Entertainment',
    spent: 2000,
    limit: 2500,
    color: 'bg-pink-400',
  },
  {
    category: 'Shopping',
    spent: 4200,
    limit: 4000,
    color: 'bg-rose-400',
  },
]

function BudgetOverview() {
  return (
    <div className="rounded-2xl border border-white/10 bg-[#111a2b] p-6">
      <h2 className="text-lg font-semibold text-white">
        Monthly Budgets
      </h2>

      <p className="mt-1 text-sm text-slate-400">
        Track your spending against your limits
      </p>

      <div className="mt-6 space-y-6">
        {budgets.map((budget) => {
          const percentage = (budget.spent / budget.limit) * 100
          const isOverBudget = percentage > 100

          return (
            <div key={budget.category}>
              <div className="mb-2 flex items-center justify-between">
                <span className="text-sm font-medium text-slate-200">
                  {budget.category}
                </span>

                <span className={`text-sm font-medium ${
                  isOverBudget ? 'text-rose-400' : 'text-slate-400'
                }`}>
                  ₹{budget.spent.toLocaleString('en-IN')} / ₹{budget.limit.toLocaleString('en-IN')}
                </span>
              </div>

              <div className="h-2 overflow-hidden rounded-full bg-white/10">
                <div
                  className={`h-full rounded-full ${budget.color}`}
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
    </div>
  )
}

export default BudgetOverview
