import React from 'react'
import type { SearchItem } from '../ui/App'

type Props = {
  items: SearchItem[]
  onOpen: (asin: string) => void
}

export const ResultsGrid: React.FC<Props> = ({ items, onOpen }) => {
  if (!items?.length) {
    return <div className="mt-8 text-gray-500">No results yet. Try a search.</div>
  }
  return (
    <div className="grid sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 mt-6">
      {items.map((it) => (
        <div key={it.asin} className="border rounded bg-white p-3 shadow-sm flex flex-col">
          {it.image && (
            <img src={it.image} alt={it.title} className="h-40 object-contain" />
          )}
          <div className="font-medium mt-2 line-clamp-2">{it.title}</div>
          <div className="text-sm text-gray-600 mt-1">{it.price ?? '—'}</div>
          <div className="text-sm text-gray-500">⭐ {it.rating ?? 'N/A'} ({it.reviews_count ?? 0})</div>
          <div className="mt-auto flex gap-2 pt-3">
            <button
              onClick={() => onOpen(it.asin)}
              className="bg-blue-600 text-white rounded px-3 py-1"
            >
              Details
            </button>
            {it.url && (
              <a
                href={it.url}
                target="_blank"
                rel="noreferrer"
                className="border rounded px-3 py-1"
              >
                Amazon
              </a>
            )}
          </div>
        </div>
      ))}
    </div>
  )
}
