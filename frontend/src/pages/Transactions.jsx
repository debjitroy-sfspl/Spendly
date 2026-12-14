
import { useEffect, useState } from 'react'
import api from '../api/axios'
import { Pencil, Trash2 } from 'lucide-react'
import ExpenseForm from '../components/expenses/ExpenseForm'

function Transactions() {
  const [transactions, setTransactions] = useState([])
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [selectedTransaction, setSelectedTransaction] = useState(null)

  const totalExpenses = transactions.reduce(
    (total, transaction) => total + Number(transaction.amount),
    0
  )

  const totalTransactions = transactions.length

  const averageExpense =
    totalTransactions > 0 ? totalExpenses / totalTransactions : 0

  const handleDelete = async (transactionId) => {
    const confirmed = window.confirm(
      'Are you sure you want to delete this transaction?'
    )

    if (!confirmed) return

    try {
      await api.delete(`/expenses/${transactionId}`)

      setTransactions((prev) =>
        prev.filter((transaction) => transaction.id !== transactionId)
      )

      alert('Transaction deleted successfully!')
    } catch (error) {
      console.error('Failed to delete transaction:', error)
      alert(error.response?.data?.detail || 'Failed to delete transaction.')
    }
  }
  const handleEdit = (transaction) => {
    console.log('Selected transaction:', transaction)
    setSelectedTransaction(transaction)
  }
  const handleUpdate = async (formData) => {
    try {
      await api.put(`/expenses/${selectedTransaction.id}`, {
        ...formData,
        note: formData.note || null,
      })

      setTransactions((prev) =>
        prev.map((transaction) =>
          transaction.id === selectedTransaction.id
            ? { ...transaction, ...formData }
            : transaction
        )
      )

      setSelectedTransaction(null)
      alert('Transaction updated successfully!')
    } catch (error) {
      console.error('Failed to update transaction:', error)
      alert(error.response?.data?.detail || 'Failed to update transaction.')
    }
  }
  useEffect(() => {
    const fetchTransactions = async () => {
      try {
        const [expensesResponse, categoriesResponse] = await Promise.all([
          api.get('/expenses/'),
          api.get('/categories/'),
        ])

        setTransactions(expensesResponse.data)
        setCategories(categoriesResponse.data)
      } catch (error) {
        console.error('Failed to fetch transactions:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchTransactions()
  }, [])

  return (
    <div>
      <h1 className="text-3xl font-bold text-white">
        Transactions
      </h1>

      <p className="mt-2 text-slate-400">
        View and manage all your income and expenses.
      </p>
      {/* Display the transaction summary cards */}
      <div className="mt-8 grid grid-cols-1 gap-5 md:grid-cols-3">
        {/* Total Transaction Amount */}
        <div className="rounded-2xl border border-white/10 bg-[#111a2b] p-6">
          <p className="text-sm text-slate-400">Total Expenses</p>

          <h2 className="mt-3 text-2xl font-bold text-white">
            ₹{totalExpenses.toLocaleString('en-IN', {
              minimumFractionDigits: 2,
              maximumFractionDigits: 2,
            })}
          </h2>
        </div>
        {/* Total Number of Transaction Card */}
        <div className="rounded-2xl border border-white/10 bg-[#111a2b] p-6">
          <p className="text-sm text-slate-400">Total Transactions</p>

          <h2 className="mt-3 text-2xl font-bold text-white">
            {totalTransactions}
          </h2>
        </div>
        {/* Average Transaction Card */}
        <div className="rounded-2xl border border-white/10 bg-[#111a2b] p-6">
          <p className="text-sm text-slate-400">Average Expense</p>

          <h2 className="mt-3 text-2xl font-bold text-white">
            ₹{averageExpense.toLocaleString('en-IN', {
              minimumFractionDigits: 2,
              maximumFractionDigits: 2,
            })}
          </h2>
        </div>
      </div>
      <div className="mt-8 overflow-x-auto rounded-2xl border border-white/10 bg-[#111a2b]">
        {loading ? (
          <p className="p-6 text-slate-400">Loading transactions...</p>
        ) : transactions.length === 0 ? (
          <p className="p-6 text-slate-400">No transactions found.</p>
        ) : (
          <table className="w-full text-left">
            <thead className="border-b border-white/10 text-sm text-slate-400">
              <tr>
                <th className="p-4">Description</th>
                <th className="p-4">Category</th>
                <th className="p-4">Date</th>
                <th className="p-4">Amount</th>
                <th className="p-4 text-right">Actions</th>
              </tr>
            </thead>

            <tbody>
              {transactions.map((transaction) => {
                const category = categories.find(
                  (item) => item.id === transaction.category_id
                )

                return (
                  <tr
                    key={transaction.id}
                    className="border-b border-white/5 text-sm text-white"
                  >
                    <td className="p-4">
                      {transaction.note || 'Expense'}
                    </td>

                    <td className="p-4 text-slate-400">
                      {category?.name || 'Unknown category'}
                    </td>

                    <td className="p-4 text-slate-400">
                      {new Date(
                        `${transaction.expense_date}T00:00:00`
                      ).toLocaleDateString('en-IN')}
                    </td>

                    <td className="p-4 font-semibold">
                      ₹{Number(transaction.amount).toLocaleString('en-IN', {
                        minimumFractionDigits: 2,
                        maximumFractionDigits: 2,
                      })}
                    </td>
                    <td className="p-4">
                      <div className="flex justify-end gap-3">
                        <button onClick={() => handleEdit(transaction)} className="rounded-lg p-2 text-blue-400 transition hover:bg-blue-400/10" title="Edit transaction" >
                          <Pencil size={18} />
                        </button>

                        <button onClick={() => handleDelete(transaction.id)} className="rounded-lg p-2 text-red-400 transition hover:bg-red-400/10" title="Delete transaction">
                          <Trash2 size={18} />
                        </button>
                      </div>
                    </td>
                  </tr>
                )
              })}
            </tbody>
          </table>
        )}
      </div>
      {selectedTransaction && (
        <ExpenseForm
          initialData={selectedTransaction}
          onClose={() => setSelectedTransaction(null)}
          onSubmit={handleUpdate}
        />
      )}
    </div>
  )
}

export default Transactions
