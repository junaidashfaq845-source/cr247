// Shared helpers for the admin API (Vercel serverless functions, Node 18+).
const crypto = require('crypto');
const COOKIE = 'cr247_admin';
const MAX_AGE = 8 * 60 * 60; // 8 hours

const sha = (s) => crypto.createHash('sha256').update(String(s)).digest();
const safeEq = (a, b) => crypto.timingSafeEqual(sha(a), sha(b));
const sign = (data) => crypto.createHmac('sha256', process.env.SESSION_SECRET || '').update(data).digest('base64url');

function secretOk() {
  return (process.env.SESSION_SECRET || '').length >= 24 && !!process.env.ADMIN_PASSWORD;
}
function makeToken() {
  const body = Buffer.from(JSON.stringify({ exp: Date.now() + MAX_AGE * 1000 })).toString('base64url');
  return body + '.' + sign(body);
}
function readCookie(req, name) {
  for (const part of String(req.headers.cookie || '').split(';')) {
    const p = part.trim(); const i = p.indexOf('=');
    if (i > 0 && p.slice(0, i) === name) return p.slice(i + 1);
  }
  return '';
}
function isAuthed(req) {
  if (!secretOk()) return false;
  const [body, sig] = readCookie(req, COOKIE).split('.');
  if (!body || !sig || !safeEq(sig, sign(body))) return false;
  try { return JSON.parse(Buffer.from(body, 'base64url').toString()).exp > Date.now(); } catch (e) { return false; }
}
function setCookie(res, token, maxAge) {
  res.setHeader('Set-Cookie', `${COOKIE}=${token}; HttpOnly; Secure; SameSite=Strict; Path=/; Max-Age=${maxAge}`);
}
function send(res, status, obj) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.end(JSON.stringify(obj));
}
// Writes must come from our own admin page (custom header + same origin).
function sameSiteWrite(req) {
  if (req.headers['x-requested-with'] !== 'cr247-admin') return false;
  const o = req.headers.origin;
  if (!o) return true;
  try { return new URL(o).host === req.headers.host; } catch (e) { return false; }
}
// Very small in-memory limiter for wrong passwords (best effort on serverless).
const fails = new Map();
function limited(ip) {
  const f = fails.get(ip); return !!f && f.n >= 5 && Date.now() < f.until;
}
function noteFail(ip) {
  const f = fails.get(ip) || { n: 0, until: 0 }; f.n += 1; f.until = Date.now() + 15 * 60 * 1000; fails.set(ip, f);
}
function clearFails(ip) { fails.delete(ip); }
const clientIp = (req) => String(req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '').split(',')[0].trim();
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

module.exports = { COOKIE, MAX_AGE, safeEq, secretOk, makeToken, isAuthed, setCookie, send, sameSiteWrite, limited, noteFail, clearFails, clientIp, sleep };
