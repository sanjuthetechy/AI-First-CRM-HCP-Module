import React from 'react';
import InteractionForm from './components/InteractionForm';
import ChatInterface from './components/ChatInterface';
import InteractionHistory from './components/InteractionHistory';
import { Stethoscope, LogOut, Settings, Bell } from 'lucide-react';

function App() {
  return (
    <div className="min-h-screen bg-slate-50 flex flex-col font-sans">
      {/* Navbar */}
      <nav className="bg-white border-b border-slate-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 bg-brand-600 rounded-lg flex items-center justify-center text-white">
                <Stethoscope className="w-5 h-5" />
              </div>
              <span className="font-bold text-xl tracking-tight text-slate-800">
                Pharma<span className="text-brand-600">CRM</span>
              </span>
            </div>
            <div className="flex items-center gap-4">
              <button className="text-slate-400 hover:text-slate-600 transition-colors">
                <Bell className="w-5 h-5" />
              </button>
              <button className="text-slate-400 hover:text-slate-600 transition-colors">
                <Settings className="w-5 h-5" />
              </button>
              <div className="h-8 w-8 rounded-full bg-brand-100 border border-brand-200 flex items-center justify-center text-brand-700 font-medium text-sm">
                JD
              </div>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8">
          <h1 className="text-2xl font-bold text-slate-900">Log Interaction</h1>
          <p className="text-slate-500 mt-1">Record your meeting details manually or use the AI Co-Pilot.</p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6 min-h-[500px]">
          {/* Left Column - Manual Entry */}
          <div className="h-full">
             <InteractionForm />
          </div>

          {/* Right Column - Chat Interface */}
          <div className="h-full">
            <ChatInterface />
          </div>
        </div>

        {/* Bottom Section - History */}
        <div>
          <InteractionHistory />
        </div>
      </main>
    </div>
  );
}

export default App;
