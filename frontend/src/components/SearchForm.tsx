import React from 'react'

type Props = {
  value: string
  onChange: (v: string) => void
  onSubmit: () => void
  loading?: boolean
  onExport: () => void
}

export const SearchForm: React.FC<Props> = ({ value, onChange, onSubmit, loading, onExport }) => {
  return (
    <div className="flex gap-2 items-center">
      <input
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder="Search products..."
        className="flex-1 border rounded px-3 py-2"
      />
      <button
        onClick={onSubmit}
        disabled={loading}
        className="bg-blue-600 text-white rounded px-4 py-2 disabled:opacity-50"
      >
        {loading ? 'Searching...' : 'Search'}
      </button>
      <button onClick={onExport} className="bg-green-600 text-white rounded px-4 py-2">
        Export CSV
      </button>
    </div>
  )
}
