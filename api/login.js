const L = require('./_lib');

module.exports = async (req, res) => {
  if (req.method !== 'POST') return L.send(res, 405, { error: 'Method not allowed' });
  if (!L.secretOk()) return L.send(res, 500, { error: 'Admin is not configured yet. Set ADMIN_PASSWORD and SESSION_SECRET in Vercel.' });
  if (!L.sameSiteWrite(req)) return L.send(res, 403, { error: 'Blocked' });
  const ip = L.clientIp(req);
  if (L.limited(ip)) return L.send(res, 429, { error: 'Too many wrong attempts. Try again in 15 minutes.' });
  const pw = (req.body && req.body.password) || '';
  if (!pw || !L.safeEq(pw, process.env.ADMIN_PASSWORD)) {
    L.noteFail(ip); await L.sleep(700);
    return L.send(res, 401, { error: 'Wrong password' });
  }
  L.clearFails(ip);
  L.setCookie(res, L.makeToken(), L.MAX_AGE);
  return L.send(res, 200, { ok: true });
};
