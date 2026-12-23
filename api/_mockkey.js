// Shared lock for the paid AI marking endpoints while the tests are private. Not a public endpoint (leading underscore).
const { createHash, timingSafeEqual } = require('crypto');
const HASH = Buffer.from('88d668b2b9b8b31b57991aed66bfeb8c441589435d3348ec3dd654f1c882f1df', 'hex');
module.exports = req => {
  const k = String((req.headers && req.headers['x-pe-key']) || '');
  return k.length > 0 && k.length < 100 && timingSafeEqual(createHash('sha256').update(k).digest(), HASH);
};
