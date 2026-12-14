
import { useEffect, useState } from 'react'
import { ShoppingBag, Wallet } from 'lucide-react'
import api from '../../api/axios'

function RecentTransactions({ refreshTrigger }) {
  const [transactions, setTransactions] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchTransactions = async () => {
      try {
        const [
          expensesResponse,
          categoriesResponse,
          adjustmentsResponse,
        ] = await Promise.all([
          api.get('/expenses/'),
          api.get('/categories/'),
          api.get('/balance-adjustments/'),
        ])

        const categories = categoriesResponse.data

        const expenses = expensesResponse.data.map((expense) => {
          const category = categories.find(
            (item) => item.id === expense.category_id
          )

          return {
            id: `expense-${expense.id}`,
            title: expense.note || category?.name || 'Expense',
            category: category?.name || 'Unknown category',
            date: expense.expense_date,
            amount: Number(expense.amount),
            type: 'expense',
          }
        })

        const adjustments = adjustmentsResponse.data.map((adjustment) => ({
          id: `adjustment-${adjustment.id}`,
          title: adjustment.note || 'Money Added',
          category: 'Money Added',
          date: adjustment.adjustment_date,
          amount: Number(adjustment.amount),
          type: 'adjustment',
        }))

        const allTransactions = [...expenses, ...adjustments]

        allTransactions.sort(
          (a, b) => new Date(b.date) - new Date(a.date)
        )

        setTransactions(allTransactions.slice(0, 4))
      } catch (error) {
        console.error('Failed to fetch transactions:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchTransactions()
  }, [refreshTrigger])

  return (
    <div className="mt-8 rounded-2xl border border-white/10 bg-[#111a2b] p-6">
      <div className="mb-6 flex items-center justify-between">
        <h2 className="text-lg font-semibold text-white">
          Recent Transactions
        </h2>

        <button className="text-sm text-cyan-400 hover:text-cyan-300">
          View all
        </button>
      </div>

      {loading ? (
        <p className="text-sm text-slate-400">Loading transactions...</p>
      ) : transactions.length === 0 ? (
        <p className="text-sm text-slate-400">
          No transactions available yet.
        </p>
      ) : (
        <div className="space-y-5">
          {transactions.map((transaction) => (
            <div
              key={transaction.id}
              className="flex items-center justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <div className={`rounded-xl p-3 ${
                  transaction.type === 'adjustment'
                    ? 'bg-emerald-400/10 text-emerald-400'
                    : 'bg-white/5 text-cyan-400'
                }`}>
                  {transaction.type === 'adjustment' ? (
                    <Wallet size={20} />
                  ) : (
                    <ShoppingBag size={20} />
                  )}
                </div>

                <div>
                  <p className="text-sm font-medium text-white">
                    {transaction.title}
                  </p>
                  <p className="mt-1 text-xs text-slate-500">
                    {transaction.category} · {new Date(
                      `${transaction.date}T00:00:00`
                    ).toLocaleDateString('en-IN', {
                      day: '2-digit',
                      month: 'short',
                      year: 'numeric',
                    })}
                  </p>
                </div>
              </div>

              <p className={`whitespace-nowrap text-sm font-semibold ${
                transaction.type === 'adjustment'
                  ? 'text-emerald-400'
                  : 'text-white'
              }`}>
                {transaction.type === 'adjustment' ? '+' : '-'}₹
                {transaction.amount.toLocaleString('en-IN', {
                  minimumFractionDigits: 2,
                  maximumFractionDigits: 2,
                })}
              </p>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default RecentTransactions
