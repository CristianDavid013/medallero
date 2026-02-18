import os

def update_app_jsx():
    path = os.path.join(os.getcwd(), 'src', 'App.jsx')
    content = """
import React, { useState, useEffect } from 'react';
import { Medal, Trash2, Plus, Minus } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

// List of LatAm countries with flags (emojis)
const COUNTRIES = [
  { name: 'Argentina', flag: '🇦🇷' },
  { name: 'Bolivia', flag: '🇧🇴' },
  { name: 'Brasil', flag: '🇧🇷' },
  { name: 'Chile', flag: '🇨🇱' },
  { name: 'Colombia', flag: '🇨🇴' },
  { name: 'Costa Rica', flag: '🇨🇷' },
  { name: 'Cuba', flag: '🇨🇺' },
  { name: 'Ecuador', flag: '🇪🇨' },
  { name: 'El Salvador', flag: '🇸🇻' },
  { name: 'Guatemala', flag: '🇬🇹' },
  { name: 'Honduras', flag: '🇭🇳' },
  { name: 'México', flag: '🇲🇽' },
  { name: 'Nicaragua', flag: '🇳🇮' },
  { name: 'Panamá', flag: '🇵🇦' },
  { name: 'Paraguay', flag: '🇵🇾' },
  { name: 'Perú', flag: '🇵🇪' },
  { name: 'Rep. Dominicana', flag: '🇩🇴' },
  { name: 'Uruguay', flag: '🇺🇾' },
  { name: 'Venezuela', flag: '🇻🇪' },
];

function App() {
  const [athletes, setAthletes] = useState([]);
  const [name, setName] = useState('');
  const [country, setCountry] = useState(COUNTRIES[0].name);

  // Sorting Logic: Gold > Silver > Bronze
  const sortedAthletes = [...athletes].sort((a, b) => {
    if (b.gold !== a.gold) return b.gold - a.gold;
    if (b.silver !== a.silver) return b.silver - a.silver;
    return b.bronze - a.bronze;
  });

  const addAthlete = (e) => {
    e.preventDefault();
    if (!name.trim()) return;

    const selectedCountry = COUNTRIES.find(c => c.name === country);
    
    const newAthlete = {
      id: Date.now(),
      name: name,
      country: selectedCountry,
      gold: 0,
      silver: 0,
      bronze: 0,
    };

    setAthletes([...athletes, newAthlete]);
    setName('');
  };

  const updateMedal = (id, type, amount) => {
    setAthletes(athletes.map(athlete => {
      if (athlete.id === id) {
        const newValue = athlete[type] + amount;
        return { ...athlete, [type]: Math.max(0, newValue) };
      }
      return athlete;
    }));
  };

  const removeAthlete = (id) => {
    setAthletes(athletes.filter(athlete => athlete.id !== id));
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 font-sans p-4 md:p-8">
      <div className="max-w-6xl mx-auto">
        <header className="mb-8 text-center">
          <h1 className="text-4xl font-extrabold text-slate-800 tracking-tight mb-2">
            🥇 Medallería Olímpica
          </h1>
          <p className="text-slate-500">Sigue el rendimiento de nuestros atletas latinos</p>
        </header>

        {/* Input Form */}
        <div className="bg-white rounded-xl shadow-lg p-6 mb-8 border border-slate-100">
          <form onSubmit={addAthlete} className="flex flex-col md:flex-row gap-4 items-end">
            <div className="flex-1 w-full">
              <label htmlFor="name" className="block text-sm font-medium text-slate-700 mb-1">
                Nombre del Atleta
              </label>
              <input
                type="text"
                id="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Ej. Mariana Pajón"
                className="w-full px-4 py-2 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all"
              />
            </div>
            
            <div className="w-full md:w-64">
              <label htmlFor="country" className="block text-sm font-medium text-slate-700 mb-1">
                País
              </label>
              <select
                id="country"
                value={country}
                onChange={(e) => setCountry(e.target.value)}
                className="w-full px-4 py-2 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all bg-white"
              >
                {COUNTRIES.map((c) => (
                  <option key={c.name} value={c.name}>
                    {c.flag} {c.name}
                  </option>
                ))}
              </select>
            </div>

            <button
              type="submit"
              className="w-full md:w-auto px-6 py-2 bg-blue-600 hover:bg-blue-700 text-white font-bold rounded-lg transition-colors shadow-md hover:shadow-lg active:scale-95 transform duration-100"
            >
              Agregar
            </button>
          </form>
        </div>

        {/* Medal Table */}
        <div className="bg-white rounded-xl shadow-xl overflow-hidden border border-slate-100">
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-slate-100 text-slate-600 text-sm uppercase tracking-wider relative z-10">
                  <th className="p-4 text-center font-bold w-16">#</th>
                  <th className="p-4 font-bold">Atleta</th>
                  <th className="p-4 text-center min-w-[140px] text-yellow-600">
                    <span className="flex flex-col items-center gap-1">
                      <Medal size={20} fill="currentColor" /> Gold
                    </span>
                  </th>
                  <th className="p-4 text-center min-w-[140px] text-slate-400">
                     <span className="flex flex-col items-center gap-1">
                      <Medal size={20} fill="currentColor" /> Silver
                    </span>
                  </th>
                  <th className="p-4 text-center min-w-[140px] text-amber-700">
                     <span className="flex flex-col items-center gap-1">
                      <Medal size={20} fill="currentColor" /> Bronze
                    </span>
                  </th>
                  <th className="p-4 text-center font-bold w-20">Total</th>
                  <th className="p-4 w-10"></th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                <AnimatePresence>
                {sortedAthletes.length === 0 ? (
                  <tr>
                    <td colSpan="7" className="p-8 text-center text-slate-400 italic">
                      Aún no hay atletas registrados. ¡Agrega uno arriba!
                    </td>
                  </tr>
                ) : (
                  sortedAthletes.map((athlete, index) => (
                    <motion.tr 
                      layout
                      key={athlete.id} 
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, scale: 0.9, transition: { duration: 0.2 } }}
                      transition={{ 
                         layout: { type: "spring", stiffness: 45, damping: 15 },
                         duration: 0.4
                      }}
                      className="hover:bg-slate-50 transition-colors group bg-white"
                    >
                      <td className="p-4 text-center font-bold text-slate-400 group-hover:text-blue-600">
                        {index + 1}
                      </td>
                      <td className="p-4">
                        <div className="flex items-center gap-3">
                          <span className="text-3xl" role="img" aria-label={`Bandera de ${athlete.country.name}`}>
                            {athlete.country.flag}
                          </span>
                          <div>
                            <p className="font-bold text-slate-800 text-lg">{athlete.name}</p>
                            <p className="text-sm text-slate-500">{athlete.country.name}</p>
                          </div>
                        </div>
                      </td>
                      
                      {/* Gold */}
                      <td className="p-4 text-center">
                        <div className="flex items-center justify-center gap-2">
                            <button 
                                onClick={() => updateMedal(athlete.id, 'gold', -1)}
                                className="w-8 h-8 flex items-center justify-center rounded-full bg-slate-100 text-slate-500 hover:bg-slate-200 transition-colors"
                            >
                                <Minus size={14} />
                            </button>
                            <span className="font-bold text-xl text-yellow-700 w-8">{athlete.gold}</span>
                            <button 
                                onClick={() => updateMedal(athlete.id, 'gold', 1)}
                                className="w-8 h-8 flex items-center justify-center rounded-full bg-yellow-100 text-yellow-700 hover:bg-yellow-200 transition-colors"
                            >
                                <Plus size={14} />
                            </button>
                        </div>
                      </td>

                      {/* Silver */}
                      <td className="p-4 text-center">
                        <div className="flex items-center justify-center gap-2">
                            <button 
                                onClick={() => updateMedal(athlete.id, 'silver', -1)}
                                className="w-8 h-8 flex items-center justify-center rounded-full bg-slate-100 text-slate-500 hover:bg-slate-200 transition-colors"
                            >
                                <Minus size={14} />
                            </button>
                            <span className="font-bold text-xl text-slate-600 w-8">{athlete.silver}</span>
                            <button 
                                onClick={() => updateMedal(athlete.id, 'silver', 1)}
                                className="w-8 h-8 flex items-center justify-center rounded-full bg-slate-100 text-slate-600 hover:bg-slate-200 ring-1 ring-slate-200 transition-colors"
                            >
                                <Plus size={14} />
                            </button>
                        </div>
                      </td>

                      {/* Bronze */}
                      <td className="p-4 text-center">
                        <div className="flex items-center justify-center gap-2">
                             <button 
                                onClick={() => updateMedal(athlete.id, 'bronze', -1)}
                                className="w-8 h-8 flex items-center justify-center rounded-full bg-slate-100 text-slate-500 hover:bg-slate-200 transition-colors"
                            >
                                <Minus size={14} />
                            </button>
                            <span className="font-bold text-xl text-amber-800 w-8">{athlete.bronze}</span>
                            <button 
                                onClick={() => updateMedal(athlete.id, 'bronze', 1)}
                                className="w-8 h-8 flex items-center justify-center rounded-full bg-orange-100 text-amber-800 hover:bg-orange-200 transition-colors"
                            >
                                <Plus size={14} />
                            </button>
                        </div>
                      </td>

                      <td className="p-4 text-center font-black text-slate-800 text-2xl">
                        {athlete.gold + athlete.silver + athlete.bronze}
                      </td>
                      
                      <td className="p-4 text-center">
                        <button 
                            onClick={() => removeAthlete(athlete.id)}
                            className="p-2 text-slate-300 hover:text-red-500 hover:bg-red-50 rounded-full transition-all"
                            title="Eliminar atleta"
                        >
                            <Trash2 size={20} />
                        </button>
                      </td>
                    </motion.tr>
                  ))
                )}
                </AnimatePresence>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
"""
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"Updated {path} with full features (Controls + Remove).")

if __name__ == "__main__":
    update_app_jsx()
