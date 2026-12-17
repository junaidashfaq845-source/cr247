const L = require('./_lib');

module.exports = async (req, res) => {
  if (req.method !== 'POST') return L.send(res, 405, { error: 'Method not allowed' });
  L.setCookie(res, '', 0);
  return L.send(res, 200, { ok: true });
};
