import { Link, useNavigate } from 'react-router-dom'
import { useState } from 'react'
import api from '../api/axios'

function Register() {
    const navigate = useNavigate()

    const [fullName, setFullName] = useState('')
    const [email, setEmail] = useState('')
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState('')
    const [password, setPassword] = useState('')
    const [confirmPassword, setConfirmPassword] = useState('')
    const [monthlyEarning, setMonthlyEarning] = useState('')
    const passwordsMatch = password === confirmPassword

    const handleSubmit = async (e) => {
      e.preventDefault()

      if (!passwordsMatch || !password || !confirmPassword) return

      try {
        setLoading(true)
        setError('')

        await api.post('/auth/register', {
            full_name: fullName,
            email,
            password,
            monthly_earning: monthlyEarning || '0',
        })

        navigate('/login')
      } catch (error) {
          const detail = error.response?.data?.detail

          if (Array.isArray(detail)) {
            setError(detail.map((item) => item.msg).join(', '))
          } else {
            setError(detail || 'Registration failed.')
          }
      } finally {
        setLoading(false)
      }
  }


  return (
    <div className="flex min-h-screen items-center justify-center px-4 py-8">
      <div className="w-full max-w-2xl rounded-2xl border border-white/10 bg-[#111a2b] p-8">
        <h1 className="text-3xl font-bold text-white">
          Spendly<span className="text-cyan-400">.</span>
        </h1>

        <h2 className="mt-8 text-2xl font-bold text-white">
          Create your account
        </h2>

        <p className="mt-2 text-slate-400">
          Start managing your money smarter.
        </p>

        <form className="mt-8 space-y-5" onSubmit={handleSubmit}>
          <div className='flex gap-5'>
            <div className='flex-1'>
              <label className="mb-2 block text-sm text-slate-300">
                Full Name
              </label>
              <input
                value = {fullName} onChange={(e)=> setFullName(e.target.value)}
                type="text"
                placeholder="Enter your full name" required minLength={3}
                className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
              />
            </div>

            <div className='flex-1'>
              <label className="mb-2 block text-sm text-slate-300">
                Email Address
              </label>
              <input
                value = {email} onChange={(e)=> setEmail(e.target.value)}
                type="email"
                placeholder="you@example.com" required
                className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
              />
            </div>
          </div>
          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Monthly Earning (₹)
            </label>
            <input
              type="number"
              min="0"
              step="0.01"
              value={monthlyEarning}
              onChange={(e) => setMonthlyEarning(e.target.value)}
              placeholder="Enter your monthly earning"
              className="w-full rounded-lg border border-white/10 bg-[#111a2b] px-4 py-3 text-white"
            />
          </div>
          <div className='flex gap-5'>
            <div className='flex-1'>
              <label className="mb-2 block text-sm text-slate-300">
                Password <small >(Minimum 8 characters)</small>
              </label>
              <input
                type="password"
                value={password} onChange={(e)=> setPassword(e.target.value)}
                placeholder="Create a password" required minLength={6}
                className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
              />
            </div>

            <div className='flex-1'> 
              <label className="mb-2 block text-sm text-slate-300">
                Confirm Password
              </label>
              <input
                type="password"
                value={confirmPassword} onChange={(e)=> setConfirmPassword(e.target.value)}
                placeholder="Confirm your password" required minLength={6}
                className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
              />
              {confirmPassword && !passwordsMatch && (
                  <p className="mt-2 text-sm text-rose-400">
                      Passwords do not match.
                  </p>
              )}
            </div>
          </div>
          {error && (
            <p className="text-sm text-rose-400">
                {error}
            </p>
          )}
          <button type="submit" disabled={loading || !passwordsMatch || !password || !confirmPassword} className="w-full rounded-xl bg-cyan-400 py-3 font-semibold text-[#080d1a] transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-40">
            {loading ? 'Creating Account...' : 'Create Account'}
          </button>
        </form>

        <p className="mt-6 text-center text-sm text-slate-400">
          Already have an account?{' '}
          <Link to="/login" className="font-semibold text-cyan-400 hover:text-cyan-300">
            Sign in
          </Link>
        </p>
      </div>
    </div>
  )
}

export default Register
