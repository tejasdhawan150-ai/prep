// Returns the visitor's country code (from Vercel's edge network) so fee boxes can show local prices.
module.exports = (req, res) => {
  const raw = String(req.headers['x-vercel-ip-country'] || '');
  const country = /^[A-Za-z]{2}$/.test(raw) ? raw.toUpperCase() : '';
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'private, no-store, max-age=0');
  res.statusCode = 200;
  res.end(JSON.stringify({ country }));
};
