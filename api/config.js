// GET  -> reads site-config.json from GitHub.   POST -> validates and commits it (Vercel then redeploys).
const L = require('./_lib');

const FILE = 'site-config.json';
const phoneOk = (s) => /^\+\d{1,3}[\d ]{6,16}$/.test(s) && s.replace(/\D/g, '').length >= 9 && s.replace(/\D/g, '').length <= 15;
const textOk = (s, n = 120) => typeof s === 'string' && s.length > 0 && s.length <= n && /^[\p{L}\p{N} &.,'’():\/-]+$/u.test(s);
const urlOk = (s) => /^https:\/\/[A-Za-z0-9.-]+(\/[A-Za-z0-9._~\/?=&%#-]*)?$/.test(s);
const emailOk = (s) => /^[^\s@<>"']+@[^\s@<>"']+\.[^\s@<>"']+$/.test(s) && s.length <= 100;

const FIELDS = ['phone', 'whatsapp', 'email', 'gtm_id', 'ga4_id', 'credit_name', 'credit_url', 'credit_whatsapp',
  'festival_name', 'festival_season', 'festival_dates', 'championship_name', 'championship_dates', 'festival_url'];

function validate(c) {
  const e = [];
  const v = (k) => (typeof c[k] === 'string' ? c[k].trim() : '');
  if (!phoneOk(v('phone'))) e.push('Phone: use the international format, for example +971 50 239 3285');
  if (!phoneOk(v('whatsapp'))) e.push('WhatsApp: use the international format, for example +971 50 239 3285');
  if (!emailOk(v('email'))) e.push('Email: enter a valid email address');
  if (v('gtm_id') && !/^GTM-[A-Z0-9]{4,12}$/.test(v('gtm_id'))) e.push('GTM ID: looks like GTM-ABC1234 (or leave empty)');
  if (v('ga4_id') && !/^G-[A-Z0-9]{6,14}$/.test(v('ga4_id'))) e.push('GA4 ID: looks like G-ABC1234567 (or leave empty)');
  if (!textOk(v('credit_name'), 60)) e.push('Credit name: letters, numbers and basic punctuation only');
  if (v('credit_url') && !urlOk(v('credit_url'))) e.push('Credit website: must start with https://');
  if (v('credit_whatsapp') && !phoneOk(v('credit_whatsapp'))) e.push('Credit WhatsApp: use the international format (or leave empty)');
  for (const [k, label] of [['festival_name', 'Festival name'], ['festival_season', 'Festival season'], ['festival_dates', 'Festival dates'], ['championship_name', 'Championship name'], ['championship_dates', 'Championship dates']]) {
    if (!textOk(v(k))) e.push(label + ': letters, numbers and basic punctuation only');
  }
  if (!urlOk(v('festival_url'))) e.push('Festival website: must start with https://');
  const clean = {}; FIELDS.forEach((k) => { clean[k] = v(k); });
  return { errors: e, clean };
}

function gh(path, opts = {}) {
  const repo = process.env.GITHUB_REPO, branch = process.env.GITHUB_BRANCH || 'main';
  return fetch(`https://api.github.com/repos/${repo}/contents/${path}${opts.method === 'PUT' ? '' : '?ref=' + encodeURIComponent(branch)}`, {
    ...opts,
    headers: { Authorization: `Bearer ${process.env.GITHUB_TOKEN}`, Accept: 'application/vnd.github+json', 'User-Agent': 'cr247-admin', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
  });
}

module.exports = async (req, res) => {
  if (!L.isAuthed(req)) return L.send(res, 401, { error: 'Please log in' });
  if (!process.env.GITHUB_TOKEN || !process.env.GITHUB_REPO) return L.send(res, 500, { error: 'GITHUB_TOKEN and GITHUB_REPO are not set in Vercel.' });
  try {
    if (req.method === 'GET') {
      const r = await gh(FILE);
      if (!r.ok) return L.send(res, 502, { error: 'Could not read settings from GitHub (' + r.status + ').' });
      const j = await r.json();
      return L.send(res, 200, { config: JSON.parse(Buffer.from(j.content, 'base64').toString('utf8')), sha: j.sha });
    }
    if (req.method === 'POST') {
      if (!L.sameSiteWrite(req)) return L.send(res, 403, { error: 'Blocked' });
      const { config, sha } = req.body || {};
      if (!config || typeof sha !== 'string' || !/^[0-9a-f]{40}$/.test(sha)) return L.send(res, 400, { error: 'Bad request' });
      const { errors, clean } = validate(config);
      if (errors.length) return L.send(res, 400, { error: 'Please fix: ' + errors.join(' | '), errors });
      const body = JSON.stringify({ message: 'Update site settings from the admin panel', sha, branch: process.env.GITHUB_BRANCH || 'main',
        content: Buffer.from(JSON.stringify(clean, null, 2) + '\n', 'utf8').toString('base64') });
      const r = await gh(FILE, { method: 'PUT', body });
      if (r.status === 409 || r.status === 422) return L.send(res, 409, { error: 'The settings changed somewhere else. Reload the page and try again.' });
      if (!r.ok) return L.send(res, 502, { error: 'GitHub did not accept the change (' + r.status + ').' });
      const j = await r.json();
      return L.send(res, 200, { ok: true, sha: j.content && j.content.sha });
    }
    return L.send(res, 405, { error: 'Method not allowed' });
  } catch (e) {
    return L.send(res, 500, { error: 'Something went wrong. Please try again.' });
  }
};
module.exports.validate = validate;
