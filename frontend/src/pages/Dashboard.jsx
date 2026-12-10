
import {
  Wallet,
  TrendingUp,
  TrendingDown,
  PiggyBank,
} from 'lucide-react'
import RecentTransactions from '../components/dashboard/RecentTransactions'
import MonthlySpending from '../components/dashboard/MonthlySpending'
import CategoryBreakdown from '../components/dashboard/CategoryBreakdown'
import BudgetOverview from '../components/dashboard/BudgetOverview'
import StatCard from '../components/dashboard/StatCard'

function Dashboard() {
  const stats = [
    {
      title: 'Total Balance',
      amount: '₹85,450.00',
      change: '+12.5% from last month',
      icon: Wallet,
    },
    {
      title: 'Monthly Income',
      amount: '₹45,000.00',
      change: '+8.2% from last month',
      icon: TrendingUp,
    },
    {
      title: 'Monthly Expenses',
      amount: '₹18,550.00',
      change: '-4.3% from last month',
      icon: TrendingDown,
    },
    {
      title: 'Total Savings',
      amount: '₹26,450.00',
      change: '+15.8% from last month',
      icon: PiggyBank,
    },
  ]

  return (
    <div>
      <h1 className="text-3xl font-bold text-white">
        Dashboard
      </h1>

      <p className="mt-2 text-slate-400">
        Welcome back! Here's your financial overview.
      </p>

      <div className="mt-8 grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
        {stats.map((stat) => (
          <StatCard key={stat.title} {...stat} />
        ))}
      </div>
      <RecentTransactions />
      <MonthlySpending />
      <div className="mt-8 grid grid-cols-1 gap-5 xl:grid-cols-2">
        <CategoryBreakdown />
        <BudgetOverview />
      </div>
    </div>
  )
}

export default Dashboard
