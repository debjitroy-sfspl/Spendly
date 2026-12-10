import { Link } from 'react-router-dom'
import { useState } from 'react'

function Register() {
    const [password, setPassword] = useState('')
    const [confirmPassword, setConfirmPassword] = useState('')
    const passwordsMatch = password === confirmPassword

  return (
    <div className="flex min-h-screen items-center justify-center px-4 py-8">
      <div className="w-full max-w-md rounded-2xl border border-white/10 bg-[#111a2b] p-8">
        <h1 className="text-3xl font-bold text-white">
          Spendly<span className="text-cyan-400">.</span>
        </h1>

        <h2 className="mt-8 text-2xl font-bold text-white">
          Create your account
        </h2>

        <p className="mt-2 text-slate-400">
          Start managing your money smarter.
        </p>

        <form className="mt-8 space-y-5" 
            onSubmit={(e) => {
                e.preventDefault()

                if (!passwordsMatch || !password || !confirmPassword) {
                return
                }

                console.log('Registration form validated successfully')
            }}
        >
          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Full Name
            </label>
            <input
              type="text"
              placeholder="Enter your full name" required minLength={3}
              className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
          </div>

          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Email Address
            </label>
            <input
              type="email"
              placeholder="you@example.com" required
              className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
          </div>

          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Password <small >(Minimum 6 characters)</small>
            </label>
            <input
              type="password"
              value={password} onChange={(e)=> setPassword(e.target.value)}
              placeholder="Create a password" required minLength={6}
              className="w-full rounded-xl border border-white/10 bg-[#080d1a] px-4 py-3 text-white outline-none focus:border-cyan-400"
            />
          </div>

          <div>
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

          <button type="submit" disabled={!passwordsMatch || !password || !confirmPassword} className="w-full rounded-xl bg-cyan-400 py-3 font-semibold text-[#080d1a] transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-40">
            Create Account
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
