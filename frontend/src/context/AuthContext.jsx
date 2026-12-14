
import { createContext, useContext, useEffect, useState } from 'react'
import api from '../api/axios'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
    const [user, setUser] = useState(null)
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        const validateUser = async () => {
        const token = localStorage.getItem('access_token')

        if (!token) {
            setLoading(false)
            return
        }

        try {
            const response = await api.get('/auth/me')
            setUser(response.data)
        } catch (error) {
            localStorage.removeItem('access_token')
            setUser(null)
        } finally {
            setLoading(false)
        }
        }

        validateUser()
    }, [])

    useEffect(() => {
        const handleStorageChange = (event) => {
            if (event.key === 'access_token') {
            if (!event.newValue) {
                setUser(null)
            } else {
                window.location.reload()
            }
            }
        }

        window.addEventListener('storage', handleStorageChange)

        return () => {
            window.removeEventListener('storage', handleStorageChange)
        }
    }, [])

    const login = (token, userData) => {
        localStorage.setItem('access_token', token)
        setUser(userData)
    }

    const logout = () => {
        localStorage.removeItem('access_token')
        setUser(null)
    }

    return (
        <AuthContext.Provider value={{ user, loading, login, logout }}>
        {children}
        </AuthContext.Provider>
    )
}

export function useAuth() {
    return useContext(AuthContext)
}
