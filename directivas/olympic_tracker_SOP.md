# Olympic Medal Tracker SOP

## Objetivo
Crear una aplicación web "Tablero de Medallería Olímpico" usando React + Tailwind CSS.

## Entradas
- Nombre del Atleta (Texto)
- País (Select, solo LatAm/Centroamérica)

## Salidas
- Tabla interactiva con ordenamiento automático (Oro > Plata > Bronce).
- Archivos generados: `package.json`, `vite.config.js`, `index.html`, `src/main.jsx`, `src/App.jsx`, `src/index.css`.

## Proceso (Lógica)
1.  **Validación**: El nombre no puede estar vacío. El país debe ser de la lista permitida.
2.  **Estado**: Array de objetos `{ id, nombre, pais, oro, plata, bronce }`.
3.  **Ordenamiento**:
    - Comparar Oros (descendente).
    - Si Oros iguales -> Comparar Platas.
    - Si Platas iguales -> Comparar Bronces.
4.  **Generación de Archivos**: Usar script de Python para crear la estructura completa del proyecto React.

## Restricciones / Trampas Conocidas
- **React State**: No mutar el estado directamente. Usar `setAthletes` con spread operator o map.
- **Tailwind**: Asegurar que `postfix.config.js` y `tailwind.config.js` estén presentes para que los estilos funcionen.
- **Vite**: El componente principal debe ser montado en un elemento con id `root` en `index.html`.
- **Animaciones**: Usar `framer-motion` (`<motion.tr layout>`) para que el cambio de posición sea visible y fluido.
- **Controles**: Agregar botones (+) y (-) para cada medalla. El contador no puede ser menor a 0.
- **Gestión**: Permitir eliminar un atleta de la lista (botón de basura).
