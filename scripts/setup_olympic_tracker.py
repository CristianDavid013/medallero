import os

def create_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"Created: {path}")

# --- File Contents ---

package_json = """
{
  "name": "olympic-medal-tracker",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "lint": "eslint . --ext js,jsx --report-unused-disable-directives --max-warnings 0",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "lucide-react": "^0.344.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.66",
    "@types/react-dom": "^18.2.22",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.19",
    "eslint": "^8.57.0",
    "eslint-plugin-react": "^7.34.1",
    "eslint-plugin-react-hooks": "^4.6.0",
    "eslint-plugin-react-refresh": "^0.4.6",
    "postcss": "^8.4.38",
    "tailwindcss": "^3.4.3",
    "vite": "^5.2.0"
  }
}
"""

vite_config_js = """
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
})
"""

index_html = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Olympic Medal Tracker</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""

src_main_jsx = """
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
"""

src_app_jsx = """
import React, { useState, useEffect } from 'react';
import { Medal } from 'lucide-react';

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

  const incrementMedal = (id, type) => {
    setAthletes(athletes.map(athlete => {
      if (athlete.id === id) {
        return { ...athlete, [type]: athlete[type] + 1 };
      }
      return athlete;
    }));
  };
  
  // Confetti effect placeholder or simple animation on win could go here

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 font-sans p-4 md:p-8">
      <div className="max-w-4xl mx-auto">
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
                <tr className="bg-slate-100 text-slate-600 text-sm uppercase tracking-wider">
                  <th className="p-4 text-center font-bold w-16">#</th>
                  <th className="p-4 font-bold">Atleta</th>
                  <th className="p-4 text-center w-24 text-yellow-600">
                    <span className="flex flex-col items-center gap-1">
                      <Medal size={20} fill="currentColor" /> Gold
                    </span>
                  </th>
                  <th className="p-4 text-center w-24 text-slate-400">
                     <span className="flex flex-col items-center gap-1">
                      <Medal size={20} fill="currentColor" /> Silver
                    </span>
                  </th>
                  <th className="p-4 text-center w-24 text-amber-700">
                     <span className="flex flex-col items-center gap-1">
                      <Medal size={20} fill="currentColor" /> Bronze
                    </span>
                  </th>
                  <th className="p-4 text-center font-bold w-20">Total</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {sortedAthletes.length === 0 ? (
                  <tr>
                    <td colSpan="6" className="p-8 text-center text-slate-400 italic">
                      Aún no hay atletas registrados. ¡Agrega uno arriba!
                    </td>
                  </tr>
                ) : (
                  sortedAthletes.map((athlete, index) => (
                    <tr 
                      key={athlete.id} 
                      className="hover:bg-slate-50 transition-colors group"
                    >
                      <td className="p-4 text-center font-bold text-slate-400 group-hover:text-blue-600">
                        {index + 1}
                      </td>
                      <td className="p-4">
                        <div className="flex items-center gap-3">
                          <span className="text-2xl" role="img" aria-label={`Bandera de ${athlete.country.name}`}>
                            {athlete.country.flag}
                          </span>
                          <div>
                            <p className="font-bold text-slate-800">{athlete.name}</p>
                            <p className="text-xs text-slate-500">{athlete.country.name}</p>
                          </div>
                        </div>
                      </td>
                      
                      {/* Gold */}
                      <td className="p-4 text-center">
                        <button 
                          onClick={() => incrementMedal(athlete.id, 'gold')}
                          className="px-3 py-1 rounded-full bg-yellow-50 text-yellow-700 font-bold hover:bg-yellow-100 ring-1 ring-yellow-200 transition-all active:scale-95"
                          title="Agregar Oro"
                        >
                          {athlete.gold}
                        </button>
                      </td>

                      {/* Silver */}
                      <td className="p-4 text-center">
                        <button 
                          onClick={() => incrementMedal(athlete.id, 'silver')}
                          className="px-3 py-1 rounded-full bg-slate-50 text-slate-600 font-bold hover:bg-slate-200 ring-1 ring-slate-200 transition-all active:scale-95"
                          title="Agregar Plata"
                        >
                          {athlete.silver}
                        </button>
                      </td>

                      {/* Bronze */}
                      <td className="p-4 text-center">
                        <button 
                          onClick={() => incrementMedal(athlete.id, 'bronze')}
                          className="px-3 py-1 rounded-full bg-orange-50 text-amber-800 font-bold hover:bg-orange-100 ring-1 ring-orange-200 transition-all active:scale-95"
                          title="Agregar Bronce"
                        >
                          {athlete.bronze}
                        </button>
                      </td>

                      <td className="p-4 text-center font-black text-slate-800 text-lg">
                        {athlete.gold + athlete.silver + athlete.bronze}
                      </td>
                    </tr>
                  ))
                )}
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

src_index_css = """
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  body {
    @apply antialiased;
  }
}
"""

postcss_config_js = """
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
"""

tailwind_config_js = """
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
"""

# --- Execution ---

def main():
    base_dir = os.getcwd()
    
    # Create files
    create_file(os.path.join(base_dir, 'package.json'), package_json)
    create_file(os.path.join(base_dir, 'vite.config.js'), vite_config_js)
    create_file(os.path.join(base_dir, 'index.html'), index_html)
    create_file(os.path.join(base_dir, 'src', 'main.jsx'), src_main_jsx)
    create_file(os.path.join(base_dir, 'src', 'App.jsx'), src_app_jsx)
    create_file(os.path.join(base_dir, 'src', 'index.css'), src_index_css)
    create_file(os.path.join(base_dir, 'postcss.config.js'), postcss_config_js)
    create_file(os.path.join(base_dir, 'tailwind.config.js'), tailwind_config_js)

    print("\\nOlympic Medal Tracker setup complete!")

if __name__ == "__main__":
    main()
