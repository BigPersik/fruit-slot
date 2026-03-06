// Для Vercel: підставляє URL API (Render) у config.json під час збірки
const fs = require('fs');
const apiUrl = process.env.VITE_API_URL || '';
fs.writeFileSync('config.json', JSON.stringify({ apiUrl }));
