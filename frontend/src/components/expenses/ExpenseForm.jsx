
import { useEffect, useState } from 'react'
import api from '../../api/axios'


function ExpenseForm({ onClose, onSubmit, initialData = null }) {

    const [categories, setCategories] = useState([])
    const [formData, setFormData] = useState({
      amount: initialData?.amount ?? '',
      category_id: initialData?.category_id ?? '',
      expense_date: initialData?.expense_date ?? new Date().toISOString().split('T')[0],
      note: initialData?.note ?? '',
    })
    const [loadingCategories, setLoadingCategories] = useState(true)

    useEffect(() => {
    const fetchCategories = async () => {
        try {
        const response = await api.get('/categories/')
        setCategories(response.data)
        } catch (error) {
        console.error('Failed to load categories:', error)
        } finally {
        setLoadingCategories(false)
        }
    }

    fetchCategories()
    }, [])

    const handleSubmit = (e) => {
        e.preventDefault()

        if (Number(formData.amount) <= 0) {
            alert('Amount must be greater than zero')
            return
        }

        if (!formData.category_id) {
            alert('Please select a category')
            return
        }

        console.log('Expense form data:', formData)
        onSubmit(formData)
    }


  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 p-4">
      <div className="w-full max-w-lg rounded-2xl border border-white/10 bg-[#111a2b] p-6 shadow-2xl">

        <div className="mb-6 flex items-center justify-between">
          <div>
            <h2 className="text-xl font-bold text-white">
              {initialData ? 'Edit Expense' : 'Add Expense'}
            </h2>
            <p className="mt-1 text-sm text-slate-400">
              {initialData ? 'Update your expense details' : 'Record a new expense'}
            </p>
          </div>

          <button
            type="button"
            onClick={onClose}
            className="rounded-lg px-3 py-2 text-slate-400 hover:bg-white/10 hover:text-white">
            ✕
          </button>
        </div>

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Amount (₹)
            </label>
            <input
            type="number"
            placeholder="Enter amount"
            min="0.01"
            step="0.01"
            required
            value={formData.amount}
            onChange={(e) =>
                setFormData({
                ...formData,
                amount: e.target.value,
                })
            }
            className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
          </div>

          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Category
            </label>
            <select
            required
            value={formData.category_id}   onChange={(e) => setFormData({...formData, category_id: e.target.value}) }
            disabled={loadingCategories || categories.length === 0}
            className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
            >
            <option value="" disabled>
                {loadingCategories
                ? 'Loading categories...'
                : categories.length === 0
                    ? 'No categories available'
                    : 'Select a category'}
            </option>

            {categories.map((category) => (
                <option key={category.id} value={category.id}>
                {category.name}
                </option>
            ))}
            </select>
          </div>

          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Expense Date
            </label>
            <input
            type="date"
            required
            value={formData.expense_date}
            onChange={(e) =>
                setFormData({
                ...formData,
                expense_date: e.target.value,
                })
            }
            className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
          </div>

          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Note
            </label>
            <textarea
            rows="3"
            placeholder="What was this expense for?"
            value={formData.note}
            onChange={(e) =>
                setFormData({
                ...formData,
                note: e.target.value,
                })
            }
            className="w-full resize-none rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
          </div>

          <div className="flex justify-end gap-3 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="rounded-xl border border-white/10 px-5 py-3 text-sm text-slate-300 hover:bg-white/5"
            >
              Cancel
            </button>

            <button type="submit" className="rounded-xl bg-cyan-400 px-5 py-3 text-sm font-semibold text-slate-950 hover:bg-cyan-300">
              {initialData ? 'Update Expense' : 'Save Expense'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default ExpenseForm
