
import Sidebar from './Sidebar'

function MainLayout({ children }) {
  return (
    <div className="flex min-h-screen bg-[#080d1a]">
      <Sidebar />

      <main className="flex-1 min-w-0 p-8">
        {children}
      </main>
    </div>
  )
}

export default MainLayout
