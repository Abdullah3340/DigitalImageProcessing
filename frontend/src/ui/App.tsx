import React, { useMemo, useState } from 'react'
import { SearchForm } from '../components/SearchForm'
import { ResultsGrid } from '../components/ResultsGrid'
import { ProductModal } from '../components/ProductModal'

export type SearchItem = {
  asin: string
  title: string
  price?: string
  rating?: number
  reviews_count?: number
  image?: string
  url?: string
}

export type ProductDetails = {
  asin: string
  title: string
  price?: string
  rating?: number
  reviews_count?: number
  images: string[]
  features: string[]
  description?: string
}

const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api'

export const App: React.FC = () => {
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState<SearchItem[]>([])
  const [error, setError] = useState<string | null>(null)
  const [selected, setSelected] = useState<ProductDetails | null>(null)

  const doSearch = async (q: string) => {
    if (!q.trim()) return
    setLoading(true)
    setError(null)
    try {
      const res = await fetch(`${API_URL}/search?q=${encodeURIComponent(q)}&page=1`)
      if (!res.ok) throw new Error('Search failed')
      const data: SearchItem[] = await res.json()
      setResults(data)
    } catch (e: any) {
      setError(e.message || 'Failed to fetch')
    } finally {
      setLoading(false)
    }
  }

  const openProduct = async (asin: string) => {
    setLoading(true)
    setError(null)
    try {
      const res = await fetch(`${API_URL}/product/${asin}`)
      if (!res.ok) throw new Error('Product fetch failed')
      const data: ProductDetails = await res.json()
      setSelected(data)
    } catch (e: any) {
      setError(e.message || 'Failed to fetch product')
    } finally {
      setLoading(false)
    }
  }

  const exportCsv = async () => {
    if (!query.trim()) return
    const res = await fetch(`${API_URL}/export/csv?q=${encodeURIComponent(query)}&page=1`)
    const blob = await res.blob()
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `amazon_${query}.csv`
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-6xl mx-auto p-6">
        <h1 className="text-3xl font-bold mb-4">Amazon Product Scraper</h1>
        <p className="text-gray-600 mb-6">Final Year Project – Search Amazon, view details, and export CSV.</p>
        <SearchForm
          value={query}
          onChange={setQuery}
          onSubmit={() => doSearch(query)}
          loading={loading}
          onExport={exportCsv}
        />
        {error && <div className="mt-4 text-red-600">{error}</div>}
        <ResultsGrid items={results} onOpen={openProduct} />
        <ProductModal data={selected} onClose={() => setSelected(null)} />
      </div>
    </div>
  )
}
