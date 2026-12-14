
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import MainLayout from './components/layout/MainLayout'
import ProtectedRoute from './components/ProtectedRoute'
import PublicRoute from './components/PublicRoute'
import Dashboard from './pages/Dashboard'
import Transactions from './pages/Transactions'
import Analytics from './pages/Analytics'
import Budgets from './pages/Budgets'
import Login from './pages/Login'
import Register from './pages/Register'
import Categories from './pages/Categories'

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>

        <Routes>
          {/* Public routes */}
          <Route element={<PublicRoute />}>
            <Route path="/" element={<Login />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
          </Route>

          {/* Protected routes */}
          <Route element={<ProtectedRoute />}>
            <Route
              path="/dashboard"
              element={
                <MainLayout>
                  <Dashboard />
                </MainLayout>
              }
            />

            <Route
              path="/transactions"
              element={
                <MainLayout>
                  <Transactions />
                </MainLayout>
              }
            />

            <Route
              path="/analytics"
              element={
                <MainLayout>
                  <Analytics />
                </MainLayout>
              }
            />

            <Route
              path="/budgets"
              element={
                <MainLayout>
                  <Budgets />
                </MainLayout>
              }
            />
          </Route>

          <Route
            path="/categories"
            element={
              <MainLayout>
                <Categories />
              </MainLayout>
            }
          />
        </Routes>

      </BrowserRouter>
    </AuthProvider>
  )
}

export default App
