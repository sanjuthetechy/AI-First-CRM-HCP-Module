import React, { useEffect } from 'react';
import { useSelector, useDispatch } from 'react-redux';
import { fetchInteractions } from '../store/interactionSlice';
import { Clock, Tag, RefreshCw } from 'lucide-react';

export default function InteractionHistory() {
  const dispatch = useDispatch();
  const { items, status } = useSelector((state) => state.interactions);

  useEffect(() => {
    dispatch(fetchInteractions());
  }, [dispatch]);

  const getSentimentColor = (sentiment) => {
    switch (sentiment?.toLowerCase()) {
      case 'positive': return 'bg-emerald-100 text-emerald-700 border-emerald-200';
      case 'negative': return 'bg-rose-100 text-rose-700 border-rose-200';
      case 'hesitant': return 'bg-amber-100 text-amber-700 border-amber-200';
      default: return 'bg-slate-100 text-slate-700 border-slate-200';
    }
  };

  return (
    <div className="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
      <div className="p-5 border-b border-slate-100 flex justify-between items-center bg-slate-50/50">
        <h2 className="text-lg font-semibold text-slate-800 flex items-center gap-2">
          <Clock className="w-5 h-5 text-brand-500" />
          Recent Interactions
        </h2>
        <button onClick={() => dispatch(fetchInteractions())} className="p-2 hover:bg-slate-200 rounded-full transition-colors text-slate-500">
           <RefreshCw className={`w-4 h-4 ${status === 'loading' ? 'animate-spin' : ''}`} />
        </button>
      </div>
      
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="bg-slate-50 text-slate-500 font-medium border-b border-slate-200">
            <tr>
              <th className="p-4">Date</th>
              <th className="p-4">HCP Name</th>
              <th className="p-4">Specialty</th>
              <th className="p-4">Topics</th>
              <th className="p-4">Sentiment</th>
              <th className="p-4">Summary</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {status === 'loading' && items.length === 0 ? (
              <tr><td colSpan="6" className="p-8 text-center text-slate-400">Loading history...</td></tr>
            ) : items.length === 0 ? (
              <tr><td colSpan="6" className="p-8 text-center text-slate-400">No interactions logged yet.</td></tr>
            ) : (
              items.map((interaction) => (
                <tr key={interaction.id} className="hover:bg-slate-50/80 transition-colors">
                  <td className="p-4 text-slate-600 whitespace-nowrap">
                    {new Date(interaction.interaction_date).toLocaleDateString()}
                  </td>
                  <td className="p-4 font-medium text-slate-800">{interaction.hcp_name}</td>
                  <td className="p-4 text-slate-600">{interaction.hcp_specialty}</td>
                  <td className="p-4">
                    <div className="flex flex-wrap gap-1">
                      {interaction.discussion_topics?.map((topic, i) => (
                        <span key={i} className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-brand-50 text-brand-700 text-xs border border-brand-100">
                          <Tag className="w-3 h-3" />
                          {topic}
                        </span>
                      ))}
                    </div>
                  </td>
                  <td className="p-4">
                    <span className={`px-2.5 py-1 rounded-full text-xs font-medium border ${getSentimentColor(interaction.sentiment)}`}>
                      {interaction.sentiment || 'Neutral'}
                    </span>
                  </td>
                  <td className="p-4 text-slate-500 max-w-xs truncate" title={interaction.summary}>
                    {interaction.summary}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
