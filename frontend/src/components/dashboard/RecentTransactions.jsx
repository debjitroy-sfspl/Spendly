
import { ShoppingBag, Car, Coffee, House } from 'lucide-react'

const transactions = [
  {
    title: 'Grocery Shopping',
    category: 'Food & Groceries',
    date: '10 Dec 2026',
    amount: '-₹2,450.00',
    icon: ShoppingBag,
  },
  {
    title: 'Uber Ride',
    category: 'Transportation',
    date: '09 Dec 2026',
    amount: '-₹350.00',
    icon: Car,
  },
  {
    title: 'Coffee',
    category: 'Food & Drinks',
    date: '09 Dec 2026',
    amount: '-₹180.00',
    icon: Coffee,
  },
  {
    title: 'House Rent',
    category: 'Housing',
    date: '08 Dec 2026',
    amount: '-₹8,000.00',
    icon: House,
  },
]

function RecentTransactions() {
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

      <div className="space-y-5">
        {transactions.map((transaction) => {
          const Icon = transaction.icon

          return (
            <div
              key={transaction.title}
              className="flex items-center justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <div className="rounded-xl bg-white/5 p-3 text-cyan-400">
                  <Icon size={20} />
                </div>

                <div>
                  <p className="text-sm font-medium text-white">
                    {transaction.title}
                  </p>
                  <p className="mt-1 text-xs text-slate-500">
                    {transaction.category} · {transaction.date}
                  </p>
                </div>
              </div>

              <p className="whitespace-nowrap text-sm font-semibold text-white">
                {transaction.amount}
              </p>
            </div>
          )
        })}
      </div>
    </div>
  )
}

export default RecentTransactions
