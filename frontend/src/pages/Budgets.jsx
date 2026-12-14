
import { useEffect, useState } from 'react'
import api from '../api/axios'

function Budgets() {
  const today = new Date()

  const [categories, setCategories] = useState([])
  const [categoryId, setCategoryId] = useState('')
  const [monthlyLimit, setMonthlyLimit] = useState('')
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [budgets, setBudgets] = useState([])
  const [budgetsLoading, setBudgetsLoading] = useState(true)
  const month = today.getMonth() + 1
  const year = today.getFullYear()
  const [editingBudgetId, setEditingBudgetId] = useState(null)
  const [editMonthlyLimit, setEditMonthlyLimit] = useState('')
  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const response = await api.get('/categories/')
        setCategories(response.data)
      } catch (error) {
        console.error('Failed to fetch categories:', error)
        setError('Failed to load categories.')
      }
    }

    fetchCategories()
  }, [])

  useEffect(() => {
    const fetchBudgets = async () => {
      try {
        const response = await api.get('/budgets/')
        setBudgets(response.data)
      } catch (error) {
        console.error('Failed to fetch budgets:', error)
      } finally {
        setBudgetsLoading(false)
      }
    }

    fetchBudgets()
  }, [])

  const handleSubmit = async (event) => {
    event.preventDefault()

    setLoading(true)
    setMessage('')
    setError('')

    try {
      await api.post('/budgets/', {
        category_id: categoryId,
        monthly_limit: monthlyLimit,
        month,
        year,
      })

      setMessage('Budget created successfully!')
      setCategoryId('')
      setMonthlyLimit('')
    } catch (error) {
      setError(
        error.response?.data?.detail || 'Failed to create budget.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h1 className="text-3xl font-bold text-white">
        Budgets
      </h1>

      <p className="mt-2 text-slate-400">
        Set spending limits and stay on top of your finances.
      </p>

      <div className="mt-8 max-w-xl rounded-2xl border border-white/10 bg-[#111a2b] p-6">
        <h2 className="text-lg font-semibold text-white">
          Create Monthly Budget
        </h2>

        <p className="mt-1 text-sm text-slate-400">
          Set a spending limit for an expense category.
        </p>

        <form onSubmit={handleSubmit} className="mt-6 space-y-5">
          <div>
            <label className="mb-2 block text-sm font-medium text-slate-300">
              Category
            </label>

            <select
              value={categoryId}
              onChange={(event) => setCategoryId(event.target.value)}
              required
              className="w-full rounded-xl border border-white/10 bg-[#0b1220] px-4 py-3 text-white outline-none focus:border-cyan-400"
            >
              <option value="">Select a category</option>

              {categories.map((category) => (
                <option key={category.id} value={category.id}>
                  {category.name}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="mb-2 block text-sm font-medium text-slate-300">
              Monthly Budget Limit (₹)
            </label>

            <input
              type="number"
              min="0.01"
              step="0.01"
              value={monthlyLimit}
              onChange={(event) => setMonthlyLimit(event.target.value)}
              placeholder="e.g. 6000"
              required
              className="w-full rounded-xl border border-white/10 bg-[#0b1220] px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
          </div>

          <div>
            <label className="mb-2 block text-sm font-medium text-slate-300">
              Budget Period
            </label>

            <input
              type="text"
              value={today.toLocaleDateString('en-IN', {
                month: 'long',
                year: 'numeric',
              })}
              disabled
              className="w-full rounded-xl border border-white/10 bg-[#0b1220] px-4 py-3 text-slate-400"
            />
          </div>

          {message && (
            <p className="text-sm text-emerald-400">{message}</p>
          )}

          {error && (
            <p className="text-sm text-rose-400">{error}</p>
          )}

          <button
            type="submit"
            disabled={loading || categories.length === 0}
            className="w-full rounded-xl bg-cyan-400 px-4 py-3 font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? 'Creating Budget...' : 'Create Budget'}
          </button>
        </form>
      </div>
      <div className="mt-8">
        <h2 className="text-xl font-semibold text-white">
          Your Monthly Budgets
        </h2>

        {budgetsLoading ? (
          <p className="mt-4 text-slate-400">Loading budgets...</p>
        ) : budgets.length === 0 ? (
          <p className="mt-4 text-slate-400">
            No budgets created for this month yet.
          </p>
        ) : (
          <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2">
            {budgets.map((budget) => {
              const category = categories.find(
                (item) => item.id === budget.category_id
              )

              return (
                <div
                  key={budget.id}
                  className="rounded-2xl border border-white/10 bg-[#111a2b] p-5"
                >
                  <h3 className="text-lg font-semibold text-white">
                    {category?.name || 'Unknown Category'}
                  </h3>

                  <p className="mt-2 text-sm text-slate-400">
                    Monthly spending limit
                  </p>

                  <p className="mt-1 text-2xl font-bold text-cyan-400">
                    ₹{Number(budget.monthly_limit).toLocaleString('en-IN')}
                  </p>
                  <button
                    onClick={() => {
                      setEditingBudgetId(budget.id)
                      setEditMonthlyLimit(String(budget.monthly_limit))
                    }}
                    className="mt-4 mr-2 rounded-lg border border-cyan-400/30 px-4 py-2 text-sm font-medium text-cyan-400 transition hover:bg-cyan-400/10"
                  >
                    Edit Budget
                  </button>
                  <button
                    onClick={async () => {
                      const confirmed = window.confirm(
                        'Are you sure you want to delete this budget?'
                      )

                      if (!confirmed) return

                      try {
                        await api.delete(`/budgets/${budget.id}`)

                        setBudgets((previousBudgets) =>
                          previousBudgets.filter((item) => item.id !== budget.id)
                        )
                      } catch (error) {
                        alert(
                          error.response?.data?.detail || 'Failed to delete budget.'
                        )
                      }
                    }}
                    className="mt-4 rounded-lg border border-red-500/30 px-4 py-2 text-sm font-medium text-red-400 transition hover:bg-red-500/10"
                  >
                    Delete Budget
                  </button>
                  {editingBudgetId === budget.id && (
                    <form
                      onSubmit={async (event) => {
                        event.preventDefault()

                        try {
                          await api.put(`/budgets/${budget.id}`, {
                            category_id: budget.category_id,
                            monthly_limit: editMonthlyLimit,
                            month: budget.month,
                            year: budget.year,
                          })

                          setBudgets((previousBudgets) =>
                            previousBudgets.map((item) =>
                              item.id === budget.id
                                ? { ...item, monthly_limit: editMonthlyLimit }
                                : item
                            )
                          )

                          setEditingBudgetId(null)
                          setEditMonthlyLimit('')
                        } catch (error) {
                          alert(
                            error.response?.data?.detail || 'Failed to update budget.'
                          )
                        }
                      }}
                      className="mt-5 space-y-3"
                    >
                      <label className="block text-sm font-medium text-slate-300">
                        Updated Monthly Limit (₹)
                      </label>

                      <input
                        type="number"
                        min="0.01"
                        step="0.01"
                        value={editMonthlyLimit}
                        onChange={(event) => setEditMonthlyLimit(event.target.value)}
                        required
                        className="w-full rounded-xl border border-white/10 bg-[#0b1220] px-4 py-3 text-white outline-none focus:border-cyan-400"
                      />

                      <div className="flex gap-2">
                        <button
                          type="submit"
                          className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
                        >
                          Save Changes
                        </button>

                        <button
                          type="button"
                          onClick={() => {
                            setEditingBudgetId(null)
                            setEditMonthlyLimit('')
                          }}
                          className="rounded-lg border border-white/10 px-4 py-2 text-sm text-slate-300 hover:bg-white/5"
                        >
                          Cancel
                        </button>
                      </div>
                    </form>
                  )}
                </div>
                
              )
            })}
          </div>
        )}
      </div>
    </div>
  )
}

export default Budgets
