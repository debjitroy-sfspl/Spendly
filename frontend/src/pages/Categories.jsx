import { useEffect, useState } from 'react'
import api from '../api/axios'
import { Pencil, Trash2 } from 'lucide-react'

function Categories() {
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [isFormOpen, setIsFormOpen] = useState(false)
  const [formData, setFormData] = useState({name: '', description: ''})
  const [successMessage, setSuccessMessage] = useState('')
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [deletingCategoryId, setDeletingCategoryId] = useState(null)
  const [editingCategory, setEditingCategory] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setIsSubmitting(true)
    setSuccessMessage('')

    try {
      const payload = {
        name: formData.name,
        description: formData.description || null,
      }

      if (editingCategory) {
        await api.put(`/categories/${editingCategory.id}`, payload)
      } else {
        await api.post('/categories/', payload)
      }

      setFormData({
        name: '',
        description: '',
      })

      setIsFormOpen(false)
      setSuccessMessage(
        editingCategory
          ? 'Category updated successfully!'
          : 'Category created successfully!'
      )
      setEditingCategory(null)
      fetchCategories()
    } catch (error) {
      console.error('Failed to create category:', error)

      alert(
        error.response?.data?.detail ||
        'Failed to create category. Please try again.'
      )
    } finally {
      setIsSubmitting(false)
    }
  }

  useEffect(() => {
    fetchCategories()
  }, [])

  const fetchCategories = async () => {
    try {
      const response = await api.get('/categories/')
      setCategories(response.data)
    } catch (error) {
      console.error('Failed to fetch categories:', error)
    } finally {
      setLoading(false)
    }
  }
  // Delete a Category
  const handleDelete = async (categoryId) => {
    const confirmed = window.confirm(
      'Are you sure you want to delete this category?'
    )

    if (!confirmed) return

    setDeletingCategoryId(categoryId)

    try {
      await api.delete(`/categories/${categoryId}`)

      setSuccessMessage('Category deleted successfully!')
      fetchCategories()
    } catch (error) {
      console.error('Failed to delete category:', error)

      alert(
        error.response?.data?.detail ||
        'Failed to delete category. Please try again.'
      )
    } finally {
      setDeletingCategoryId(null)
    }
  }
  const handleEdit = (category) => {
    setEditingCategory(category)

    setFormData({
      name: category.name,
      description: category.description || '',
    })

    setIsFormOpen(true)
    setSuccessMessage('')
  }
  return (
    <div>
      <h1 className="text-3xl font-bold text-white">
        Categories
      </h1>

      <p className="mt-2 text-sm text-slate-400">
        Organise and manage your expense categories.
      </p>
      <button onClick={() => {
          setIsFormOpen(!isFormOpen)
          setEditingCategory(null)
          setFormData({ name: '', description: '' })
        }}  className="mt-6 rounded-lg bg-indigo-600 px-5 py-2.5 text-sm font-medium text-white hover:bg-indigo-500">
        {isFormOpen ? 'Cancel' : editingCategory ? 'Editing Category' : '+ Add Category'}
      </button>
      {successMessage && (
        <p className="mt-4 text-sm text-green-400">
          {successMessage}
        </p>
      )}
      {/*===============Category FORM=========== */}
      {isFormOpen && (
        <form onSubmit={handleSubmit} className="mt-6 max-w-lg space-y-4 rounded-xl border border-slate-700 bg-slate-900 p-6">
          <h2 className="text-lg font-semibold text-white">
            {editingCategory ? 'Edit Category' : 'Create New Category'}
          </h2>
          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Category Name
            </label>
            <input
              type="text"
              value={formData.name}
              onChange={(e) =>
                setFormData({ ...formData, name: e.target.value })
              }
              placeholder="e.g. Food"
              className="w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-2.5 text-white outline-none focus:border-indigo-500"
              required
            />
          </div>

          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Description
            </label>
            <textarea
              value={formData.description}
              onChange={(e) =>
                setFormData({ ...formData, description: e.target.value })
              }
              placeholder="Optional description"
              rows="3"
              className="w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-2.5 text-white outline-none focus:border-indigo-500"
            />
          </div>

          <button type="submit" disabled={isSubmitting}
            className="rounded-lg bg-indigo-600 px-5 py-2.5 text-sm font-medium text-white hover:bg-indigo-500 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {isSubmitting
              ? 'Saving...'
              : editingCategory
                ? 'Update Category'
                : 'Save Category'}
          </button>
        </form>
      )}
      <div className="mt-8">
        {loading ? (
          <p className="text-slate-400">Loading categories...</p>
        ) : categories.length === 0 ? (
          <p className="text-slate-400">No categories created yet.</p>
        ) : (
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-3">
            {categories.map((category) => (
              <div key={category.id}  className="flex items-start justify-between rounded-xl border border-white/10 bg-[#111a2b] p-5">
                <div>
                  <h3 className="font-semibold text-white">
                    {category.name}
                  </h3>

                  <p className="mt-2 text-sm text-slate-400">
                    {category.description || 'No description'}
                  </p>
                </div>
                <div>
                  <button onClick={() => handleEdit(category)} title="Edit category"
                    className="rounded-lg p-2 text-indigo-400 transition hover:bg-indigo-500/10 hover:text-indigo-300"
                  >
                    <Pencil size={18} />
                  </button>
                  <button onClick={() => handleDelete(category.id)} disabled={deletingCategoryId === category.id}
                    className="mt-4 rounded-lg text-red-400 p-2 text-sm font-medium text-red-400 hover:bg-red-600/30 disabled:cursor-not-allowed disabled:opacity-50"
                  >
                    {deletingCategoryId === category.id ? (
                      <span className="text-xs">...</span>
                    ) : (
                      <Trash2 size={18} />
                    )}
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default Categories