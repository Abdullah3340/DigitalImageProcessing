import React from 'react'
import type { ProductDetails } from '../ui/App'

type Props = {
  data: ProductDetails | null
  onClose: () => void
}

export const ProductModal: React.FC<Props> = ({ data, onClose }) => {
  if (!data) return null
  return (
    <div className="fixed inset-0 bg-black/40 flex items-center justify-center p-4">
      <div className="bg-white rounded shadow-lg max-w-3xl w-full p-4">
        <div className="flex justify-between items-center">
          <h2 className="text-xl font-semibold">{data.title}</h2>
          <button onClick={onClose} className="text-gray-600">✕</button>
        </div>
        <div className="grid md:grid-cols-2 gap-4 mt-4">
          <div className="space-y-2">
            {data.images?.slice(0, 4).map((src, idx) => (
              <img key={idx} src={src} className="w-full object-contain" />
            ))}
          </div>
          <div>
            <div className="text-gray-700">Price: {data.price ?? '—'}</div>
            <div className="text-gray-700">Rating: {data.rating ?? 'N/A'} ({data.reviews_count ?? 0})</div>
            <ul className="list-disc pl-5 mt-2 space-y-1">
              {data.features?.map((f, i) => (
                <li key={i} className="text-sm text-gray-700">{f}</li>
              ))}
            </ul>
            {data.description && <p className="mt-3 text-sm text-gray-600">{data.description}</p>}
          </div>
        </div>
      </div>
    </div>
  )
}
