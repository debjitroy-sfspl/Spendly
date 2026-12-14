import { useState } from 'react'

function BalanceAdjustmentForm({ onClose, onSubmit }) {
    const [amount, setAmount] = useState('')
    const [adjustmentDate, setAdjustmentDate] = useState(
        new Date().toISOString().split('T')[0]
    )
    const [note, setNote] = useState('')
    const handleSubmit = (e) => {
        e.preventDefault()

        onSubmit({
            amount,
            adjustment_date: adjustmentDate,
            note: note.trim() || null,
        })
    }
    return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 px-4">
        <div className="w-full max-w-md rounded-2xl border border-slate-700 bg-slate-900 p-6 shadow-xl">

        <div className="mb-6 flex items-center justify-between">
            <h2 className="text-xl font-bold text-white">
            Add Money
            </h2>

            <button onClick={onClose} className="text-slate-400 transition hover:text-white">
            ✕
            </button>
        </div>

        <form onSubmit={handleSubmit} className="space-y-5">

            <div>
            <label className="mb-2 block text-sm font-medium text-slate-300">
                Amount (₹)
            </label>

            <input
                type="number"
                min="0.01"
                step="0.01"
                value={amount}
                onChange={(e) => setAmount(e.target.value)}
                placeholder="Enter amount"
                className="w-full rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none focus:border-cyan-400"
                required
            />
            </div>

            <div>
            <label className="mb-2 block text-sm font-medium text-slate-300">
                Adjustment Date
            </label>

            <input
                type="date"
                value={adjustmentDate}
                onChange={(e) => setAdjustmentDate(e.target.value)}
                className="w-full rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none focus:border-cyan-400"
                required
            />
            </div>

            <div>
            <label className="mb-2 block text-sm font-medium text-slate-300">
                Note (Optional)
            </label>

            <textarea
                value={note}
                onChange={(e) => setNote(e.target.value)}
                placeholder="e.g. Additional bank balance"
                rows="3"
                className="w-full resize-none rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
            </div>

            <div className="flex justify-end gap-3 pt-2">
            <button
                type="button"
                onClick={onClose}
                className="rounded-xl border border-slate-700 px-5 py-3 text-sm font-medium text-slate-300 transition hover:bg-slate-800"
            >
                Cancel
            </button>

            <button
                type="submit"
                className="rounded-xl bg-cyan-400 px-5 py-3 text-sm font-semibold text-slate-950 transition hover:bg-cyan-300"
            >
                Add Money
            </button>
            </div>

        </form>
        </div>
    </div>
    )
}

export default BalanceAdjustmentForm