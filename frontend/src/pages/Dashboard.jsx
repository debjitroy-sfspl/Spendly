
import { useAuth } from '../context/AuthContext'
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
import { useState, useEffect } from 'react'
import ExpenseForm from '../components/expenses/ExpenseForm'
import BalanceAdjustmentForm from '../components/balance-adjustments/BalanceAdjustmentForm'
import api from '../api/axios'

function Dashboard() {

  const { user } = useAuth()
  const [dashboardSummary, setDashboardSummary] = useState({
    available_balance: '0.00',
    monthly_income: '0.00',
    monthly_expenses: '0.00',
    total_savings: '0.00',
  })
  const [isExpenseFormOpen, setIsExpenseFormOpen] = useState(false)
  const [refreshTransactions, setRefreshTransactions] = useState(0)
  const [isBalanceAdjustmentFormOpen, setIsBalanceAdjustmentFormOpen] = useState(false)

  // Display the Expense Summary
  useEffect(() => {
    const fetchDashboardSummary = async () => {
      try {
        const response = await api.get('/dashboard/summary')
        setDashboardSummary(response.data)
      } catch (error) {
        console.error('Failed to fetch dashboard summary:', error)
      }
    }

    fetchDashboardSummary()
  }, [refreshTransactions])

  const handleAddExpense = async (formData) => {
    try {
      await api.post('/expenses/', {
        ...formData,
        amount: formData.amount,
        note: formData.note || null,
      })

      alert('Expense added successfully!')
      setIsExpenseFormOpen(false)
      setRefreshTransactions((prev) => prev + 1)

    } catch (error) {
      console.error('Failed to add expense:', error)

      alert(
        error.response?.data?.detail ||
        'Failed to add expense. Please try again.'
      )
    }
  }

  const handleAddBalanceAdjustment = async (formData) => {
    try {
      await api.post('/balance-adjustments/', formData)

      alert('Money added successfully!')
      setIsBalanceAdjustmentFormOpen(false)
      setRefreshTransactions((prev) => prev + 1)

    } catch (error) {
      console.error('Failed to add money:', error)

      alert(
        error.response?.data?.detail ||
        'Failed to add money. Please try again.'
      )
    }
  }
  const formatCurrency = (amount) =>
  `₹${Number(amount).toLocaleString('en-IN', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  })}`

  const stats = [
    {
      title: 'Available Balance',
      amount: formatCurrency(dashboardSummary.available_balance),
      change: 'Current remaining balance',
      icon: Wallet,
    },
    {
      title: 'Monthly Income',
      amount: formatCurrency(dashboardSummary.monthly_income),
      change: 'Income received this month',
      icon: TrendingUp,
    },
    {
      title: 'Monthly Expenses',
      amount: formatCurrency(dashboardSummary.monthly_expenses),
      change: 'Expenses this month',
      icon: TrendingDown,
    },
    {
      title: 'Total Savings',
      amount: formatCurrency(dashboardSummary.total_savings),
      change: 'Current accumulated balance',
      icon: PiggyBank,
    },
  ]

  return (
  <div>
    {/* Dashboard Header */}
    <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
      <div>
        <h1 className="text-3xl font-bold tracking-tight text-white">
          Dashboard
        </h1>

        <p className="mt-2 text-sm text-slate-400">
          Welcome back{user ? `, ${user.full_name}` : ''}. Here's your financial overview.
        </p>
      </div>

      <div className="flex flex-col gap-3 sm:flex-row">
        <button
          onClick={() => setIsBalanceAdjustmentFormOpen(true)}
          className="inline-flex items-center justify-center gap-2 rounded-xl border border-cyan-400 px-5 py-3 text-sm font-semibold text-cyan-400 transition hover:bg-cyan-400/10"
        >
          + Add Money
        </button>

        <button
          onClick={() => setIsExpenseFormOpen(true)}
          className="inline-flex items-center justify-center gap-2 rounded-xl bg-cyan-400 px-5 py-3 text-sm font-semibold text-slate-950 transition hover:bg-cyan-300"
        >
          + Add Expense
        </button>
      </div>
    </div>

    {/* Summary Cards */}
    <div className="mt-8 grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
      {stats.map((stat) => (
        <StatCard key={stat.title} {...stat} />
      ))}
    </div>

    <RecentTransactions refreshTrigger={refreshTransactions}/>
    <MonthlySpending refreshTrigger={refreshTransactions} />

    <div className="mt-8 grid grid-cols-1 gap-5 xl:grid-cols-2">
      <CategoryBreakdown refreshTrigger={refreshTransactions}/>
      <BudgetOverview refreshTrigger={refreshTransactions} />
    </div>
    {isExpenseFormOpen && (
      <ExpenseForm
        onClose={() => setIsExpenseFormOpen(false)}
        onSubmit={handleAddExpense}
      />
    )}

    {isBalanceAdjustmentFormOpen && (
      <BalanceAdjustmentForm
        onClose={() => setIsBalanceAdjustmentFormOpen(false)}
        onSubmit={handleAddBalanceAdjustment}
      />
    )}
  </div>
)
}

export default Dashboard
