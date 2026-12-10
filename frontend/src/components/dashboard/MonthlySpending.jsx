
import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from 'recharts'

const spendingData = [
  { month: 'Jan', amount: 12000 },
  { month: 'Feb', amount: 15000 },
  { month: 'Mar', amount: 11000 },
  { month: 'Apr', amount: 18000 },
  { month: 'May', amount: 14000 },
  { month: 'Jun', amount: 22000 },
  { month: 'Jul', amount: 17000 },
  { month: 'Aug', amount: 20000 },
  { month: 'Sep', amount: 16000 },
  { month: 'Oct', amount: 24000 },
  { month: 'Nov', amount: 19000 },
  { month: 'Dec', amount: 18550 },
]

function MonthlySpending() {
  return (
    <div className="mt-8 rounded-2xl border border-white/10 bg-[#111a2b] p-6">
      <div className="mb-6">
        <h2 className="text-lg font-semibold text-white">
          Monthly Spending
        </h2>
        <p className="mt-1 text-sm text-slate-400">
          Your spending trends throughout the year
        </p>
      </div>

      <div className="h-72 w-full">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={spendingData}>
            <defs>
              <linearGradient id="spendingGradient" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#22d3ee" stopOpacity={0.35} />
                <stop offset="95%" stopColor="#22d3ee" stopOpacity={0} />
              </linearGradient>
            </defs>

            <CartesianGrid stroke="#ffffff12" strokeDasharray="3 3" />

            <XAxis
              dataKey="month"
              stroke="#64748b"
              tickLine={false}
              axisLine={false}
            />

            <YAxis
              stroke="#64748b"
              tickLine={false}
              axisLine={false}
              tickFormatter={(value) => `₹${value / 1000}k`}
            />

            <Tooltip
              contentStyle={{
                backgroundColor: '#0b1220',
                border: '1px solid #334155',
                borderRadius: '12px',
                color: '#fff',
              }}
              formatter={(value) => [
                `₹${Number(value).toLocaleString('en-IN')}`,
                'Expenses',
              ]}
            />

            <Area
              type="monotone"
              dataKey="amount"
              stroke="#22d3ee"
              strokeWidth={3}
              fill="url(#spendingGradient)"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}

export default MonthlySpending
