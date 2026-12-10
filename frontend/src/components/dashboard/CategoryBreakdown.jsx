
import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer,
} from 'recharts'

const categoryData = [
  { name: 'Housing', amount: 8000, color: '#22d3ee' },
  { name: 'Food & Groceries', amount: 4500, color: '#818cf8' },
  { name: 'Transportation', amount: 2500, color: '#a78bfa' },
  { name: 'Entertainment', amount: 2000, color: '#f472b6' },
  { name: 'Others', amount: 1550, color: '#34d399' },
]

function CategoryBreakdown() {
  return (
    <div className="rounded-2xl border border-white/10 bg-[#111a2b] p-6">
      <h2 className="text-lg font-semibold text-white">
        Category Breakdown
      </h2>

      <p className="mt-1 text-sm text-slate-400">
        Where your money goes
      </p>

      <div className="mt-6 h-64 w-full">
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              data={categoryData}
              dataKey="amount"
              nameKey="name"
              cx="50%"
              cy="50%"
              innerRadius={65}
              outerRadius={95}
              paddingAngle={4}
            >
              {categoryData.map((category) => (
                <Cell key={category.name} fill={category.color} />
              ))}
            </Pie>

            <Tooltip
              formatter={(value) => [
                `₹${Number(value).toLocaleString('en-IN')}`,
                'Spent',
              ]}
              contentStyle={{
                backgroundColor: '#0b1220',
                border: '1px solid #334155',
                borderRadius: '12px',
                color: '#fff',
              }}
            />
          </PieChart>
        </ResponsiveContainer>
      </div>

      <div className="mt-4 space-y-3">
        {categoryData.map((category) => (
          <div
            key={category.name}
            className="flex items-center justify-between text-sm"
          >
            <div className="flex items-center gap-2">
              <span
                className="h-3 w-3 rounded-full"
                style={{ backgroundColor: category.color }}
              />
              <span className="text-slate-300">{category.name}</span>
            </div>

            <span className="font-medium text-white">
              ₹{category.amount.toLocaleString('en-IN')}
            </span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default CategoryBreakdown
