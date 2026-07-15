import React, { useState } from 'react';
import { useDispatch } from 'react-redux';
import { createInteraction } from '../store/interactionSlice';
import { User, Stethoscope, FileText, Send, Calendar, CheckSquare, MessageSquare } from 'lucide-react';

export default function InteractionForm() {
  const dispatch = useDispatch();
  const [formData, setFormData] = useState({
    hcp_name: '',
    hcp_specialty: '',
    discussion_topics: '',
    summary: '',
    next_steps: '',
    sentiment: 'Neutral'
  });

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const payload = {
      ...formData,
      discussion_topics: formData.discussion_topics.split(',').map(t => t.trim()).filter(t => t)
    };
    dispatch(createInteraction(payload));
    setFormData({
      hcp_name: '', hcp_specialty: '', discussion_topics: '', summary: '', next_steps: '', sentiment: 'Neutral'
    });
  };

  return (
    <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-200 h-full flex flex-col">
      <h2 className="text-xl font-semibold mb-6 text-slate-800 flex items-center gap-2">
        <FileText className="w-5 h-5 text-brand-600" />
        Manual Entry
      </h2>
      
      <form onSubmit={handleSubmit} className="flex-1 flex flex-col gap-4">
        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">HCP Name</label>
          <div className="relative">
            <User className="absolute left-3 top-2.5 w-4 h-4 text-slate-400" />
            <input type="text" name="hcp_name" value={formData.hcp_name} onChange={handleChange} required className="w-full pl-9 pr-3 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-brand-500 focus:border-brand-500 transition-all outline-none" placeholder="Dr. Sarah Jenkins" />
          </div>
        </div>

        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Specialty</label>
          <div className="relative">
            <Stethoscope className="absolute left-3 top-2.5 w-4 h-4 text-slate-400" />
            <input type="text" name="hcp_specialty" value={formData.hcp_specialty} onChange={handleChange} className="w-full pl-9 pr-3 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-brand-500 outline-none" placeholder="Oncology" />
          </div>
        </div>

        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Discussion Topics (comma separated)</label>
          <div className="relative">
            <MessageSquare className="absolute left-3 top-2.5 w-4 h-4 text-slate-400" />
            <input type="text" name="discussion_topics" value={formData.discussion_topics} onChange={handleChange} className="w-full pl-9 pr-3 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-brand-500 outline-none" placeholder="Drug X, Phase 3 Trial" />
          </div>
        </div>

        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Summary</label>
          <textarea name="summary" value={formData.summary} onChange={handleChange} rows={3} className="w-full p-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-brand-500 outline-none resize-none" placeholder="Brief overview of the meeting..."></textarea>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">Next Steps</label>
            <div className="relative">
               <Calendar className="absolute left-3 top-2.5 w-4 h-4 text-slate-400" />
               <input type="text" name="next_steps" value={formData.next_steps} onChange={handleChange} className="w-full pl-9 pr-3 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-brand-500 outline-none" placeholder="Follow up next Monday" />
            </div>
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">Sentiment</label>
            <select name="sentiment" value={formData.sentiment} onChange={handleChange} className="w-full p-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-brand-500 outline-none">
              <option>Positive</option>
              <option>Neutral</option>
              <option>Hesitant</option>
              <option>Negative</option>
            </select>
          </div>
        </div>

        <button type="submit" className="mt-auto w-full bg-brand-600 hover:bg-brand-700 text-white font-medium py-2.5 rounded-lg transition-colors flex items-center justify-center gap-2">
          <CheckSquare className="w-5 h-5" />
          Save Interaction
        </button>
      </form>
    </div>
  );
}
