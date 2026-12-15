/* EDUTECH admin service. Runs on Cloudflare Workers (free plan).
   Handles admin accounts, forgot-password emails and instant publishing. */

const J = (o, s = 200, h = {}) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json', ...h } });
const enc = new TextEncoder();
const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
const normE = (e) => String(e || '').trim().toLowerCase();
const rnd = (n) => b64u(crypto.getRandomValues(new Uint8Array(n)));

function same(a, b) { if (a.length !== b.length) return false; let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i); return r === 0; }
async function pbkdf(pw, salt) {
  const k = await crypto.subtle.importKey('raw', enc.encode(pw), 'PBKDF2', false, ['deriveBits']);
  return b64u(await crypto.subtle.deriveBits({ name: 'PBKDF2', salt: unb64u(salt), iterations: 100000, hash: 'SHA-256' }, k, 256));
}
async function hmac(secret, data) {
  const k = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return b64u(await crypto.subtle.sign('HMAC', k, enc.encode(data)));
}
async function sha(s) { return b64u(await crypto.subtle.digest('SHA-256', enc.encode(s))); }

function cors(req, env) {
  const o = req.headers.get('Origin') || '';
  const ok = String(env.ALLOWED_ORIGINS || '').split(',').map((x) => x.trim().replace(/\/$/, '')).filter(Boolean);
  const h = { 'Access-Control-Allow-Methods': 'GET,POST,OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type,Authorization', 'Access-Control-Max-Age': '86400', Vary: 'Origin' };
  if (ok.includes(o)) h['Access-Control-Allow-Origin'] = o;
  return h;
}
const admins = (env) => String(env.ADMIN_EMAILS || '').split(',').map(normE).filter(Boolean).slice(0, 2);
const validPw = (p) => typeof p === 'string' && p.length >= 8 && p.length <= 100;

async function makeToken(env, u) {
  const p = `${u.email}|${Date.now() + 7 * 864e5}|${u.v}`;
  return b64u(enc.encode(p)) + '.' + (await hmac(env.SESSION_SECRET, p));
}
async function whoIs(req, env) {
  const t = (req.headers.get('Authorization') || '').replace(/^Bearer /, '');
  const [a, s] = t.split('.');
  if (!a || !s) return null;
  let p; try { p = new TextDecoder().decode(unb64u(a)); } catch (e) { return null; }
  if (!same(s, await hmac(env.SESSION_SECRET, p))) return null;
  const [email, exp, v] = p.split('|');
  if (Date.now() > +exp) return null;
  const u = await env.EQ.get('user:' + email, 'json');
  return u && String(u.v) === v ? u : null;
}

async function sendCode(env, to, code) {
  const logo = env.LOGO_URL;
  const html = `<!doctype html><html><body style="margin:0;background:#eef4f9;font-family:Segoe UI,Arial,sans-serif;color:#1c2b3a">
<table width="100%" cellpadding="0" cellspacing="0" style="background:#eef4f9;padding:28px 12px"><tr><td align="center">
<table width="520" cellpadding="0" cellspacing="0" style="max-width:520px;width:100%;background:#ffffff;border-radius:18px;overflow:hidden;box-shadow:0 8px 30px rgba(10,37,64,.12)">
<tr><td align="center" style="background:linear-gradient(135deg,#0a2540,#0b6bcb);padding:26px 20px 18px">
<img src="${logo}" alt="EDUTECH SOLUTIONS LIMITED" width="150" style="display:block;background:#fff;border-radius:14px;padding:10px;margin:0 auto 14px">
<div style="color:#fff;font-size:18px;font-weight:700;letter-spacing:2px">EDUTECH SOLUTIONS LIMITED</div></td></tr>
<tr><td style="padding:30px 32px 8px;text-align:center">
<h1 style="margin:0 0 8px;font-size:22px;color:#0a2540">Reset your password</h1>
<p style="margin:0;color:#5b6b7b;font-size:15px;line-height:1.6">Use this verification code to choose a new password for your admin account.</p></td></tr>
<tr><td align="center" style="padding:20px 32px"><div style="display:inline-block;background:#e8f6fd;border:2px dashed #00b4e6;border-radius:14px;padding:16px 28px;font-size:36px;font-weight:700;letter-spacing:10px;color:#0a2540">${code}</div></td></tr>
<tr><td style="padding:0 32px 26px;text-align:center;color:#5b6b7b;font-size:13px;line-height:1.6">This code expires in <b>10 minutes</b>.<br>If you did not ask for it, you can safely ignore this email. Your password will not change.</td></tr>
<tr><td style="background:#f6fafd;padding:16px;text-align:center;color:#8a99a8;font-size:12px">&copy; ${new Date().getFullYear()} EDUTECH SOLUTIONS LIMITED. All rights reserved.</td></tr>
</table></td></tr></table></body></html>`;
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + env.RESEND_API_KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: env.MAIL_FROM, to: [to], subject: 'Your EDUTECH verification code: ' + code, html, text: `EDUTECH SOLUTIONS LIMITED\n\nYour verification code is ${code}. It expires in 10 minutes.\nIf you did not ask for it, ignore this email.` }),
  });
  if (!r.ok) throw new Error('mail ' + r.status);
}


/* ---- map link -> embedded map ---- */
const MAPHOST = /^(maps\.app\.goo\.gl|goo\.gl|(www\.)?google\.[a-z.]+|maps\.google\.[a-z.]+)$/;
function coordsFrom(t) {
  const m = String(t).match(/!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)/) || String(t).match(/@(-?\d+\.\d+),(-?\d+\.\d+)/) || String(t).match(/[?&](?:q|ll|center)=(-?\d+\.\d+)(?:,|%2C)(-?\d+\.\d+)/i);
  return m ? m[1] + ',' + m[2] : null;
}
const embedOf = (q) => 'https://maps.google.com/maps?q=' + encodeURIComponent(q) + '&z=16&output=embed';
async function resolveMap(link) {
  let u; try { u = new URL(link); } catch (e) { return null; }
  if (u.protocol !== 'https:' || !MAPHOST.test(u.hostname)) return null;
  let c = coordsFrom(link); if (c) return embedOf(c);
  try {
    const r = await fetch(link, { redirect: 'follow', headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36', 'Accept-Language': 'en' } });
    let fin = r.url;
    try { const f = new URL(fin); if (/consent\./.test(f.hostname) && f.searchParams.get('continue')) fin = f.searchParams.get('continue'); } catch (e) {}
    c = coordsFrom(fin) || coordsFrom(decodeURIComponent(fin));
    if (!c) { const body = (await r.text()).slice(0, 400000); c = coordsFrom(body); }
    if (c) return embedOf(c);
    const pl = fin.match(/\/place\/([^/@?]+)/);
    if (pl) return embedOf(decodeURIComponent(pl[1].replace(/\+/g, ' ')));
  } catch (e) {}
  return null;
}
async function applyMap(s) {
  const raw = String(s.mapEmbedRaw || '').trim();
  if (raw) {
    const m = raw.match(/src\s*=\s*["']([^"']+)["']/i), u = (m ? m[1] : raw).replace(/&amp;/g, '&');
    if (/^https:\/\/(www\.google\.com\/maps\/embed\?|maps\.google\.com\/maps\?)/.test(u)) { s.mapEmbed = u; return ''; }
    return 'The map embed code was not recognised, so the map was not changed.';
  }
  if (!s.mapLink) { delete s.mapEmbed; delete s.mapEmbedFor; return ''; }
  if (s.mapEmbed && s.mapEmbedFor === s.mapLink) return '';
  const e = await resolveMap(s.mapLink);
  if (e) { s.mapEmbed = e; s.mapEmbedFor = s.mapLink; return ''; }
  return 'Published, but the map on the Contact page could not read that link. Paste the map embed code in the box below it.';
}

async function mirror(env, site) {
  if (!env.GITHUB_TOKEN) return;
  const base = `https://api.github.com/repos/${env.GITHUB_OWNER}/${env.GITHUB_REPO}/contents/data/site.json`;
  const h = { Authorization: 'Bearer ' + env.GITHUB_TOKEN, Accept: 'application/vnd.github+json', 'User-Agent': 'edutech-admin' };
  const br = env.GITHUB_BRANCH || 'main';
  const cur = await fetch(base + '?ref=' + br, { headers: h });
  const sha = cur.ok ? (await cur.json()).sha : undefined;
  await fetch(base, { method: 'PUT', headers: h, body: JSON.stringify({ message: 'Content update', branch: br, sha, content: btoa(unescape(encodeURIComponent(JSON.stringify(site, null, 1)))) }) });
}

export default {
  async fetch(req, env, ctx) {
    const C = cors(req, env);
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: C });
    const url = new URL(req.url), path = url.pathname.replace(/\/+$/, '') || '/';
    const out = (o, s) => J(o, s, C);
    try {
      /* ---------- public ---------- */
      if (req.method === 'GET' && path === '/site') {
        const s = await env.EQ.get('site');
        return s ? new Response(s, { headers: { ...C, 'Content-Type': 'application/json', 'Cache-Control': 'no-cache' } }) : out({ error: 'none' }, 404);
      }
      if (req.method === 'GET' && path.startsWith('/img/')) {
        const r = await env.EQ.getWithMetadata(path.slice(5), 'arrayBuffer');
        if (!r.value) return new Response('Not found', { status: 404, headers: C });
        return new Response(r.value, { headers: { ...C, 'Content-Type': (r.metadata && r.metadata.type) || 'image/jpeg', 'Cache-Control': 'public, max-age=31536000, immutable', 'Cross-Origin-Resource-Policy': 'cross-origin' } });
      }
      if (req.method !== 'POST') return out({ error: 'Not found' }, 404);
      const body = await req.json().catch(() => ({}));
      const email = normE(body.email);

      /* ---------- create account (only the 2 approved emails) ---------- */
      if (path === '/auth/signup') {
        if (!admins(env).includes(email)) return out({ error: 'This email is not approved for admin access.' }, 403);
        if (!validPw(body.password)) return out({ error: 'Password must be at least 8 characters.' }, 400);
        if (await env.EQ.get('user:' + email)) return out({ error: 'This account already exists. Please sign in.' }, 409);
        const salt = rnd(16), u = { email, salt, hash: await pbkdf(body.password, salt), v: 1 };
        await env.EQ.put('user:' + email, JSON.stringify(u));
        return out({ token: await makeToken(env, u), email });
      }

      /* ---------- sign in ---------- */
      if (path === '/auth/login') {
        const fk = 'fail:' + email, fails = +(await env.EQ.get(fk)) || 0;
        if (fails >= 5) return out({ error: 'Too many attempts. Try again in 15 minutes or reset your password.' }, 429);
        const u = await env.EQ.get('user:' + email, 'json');
        if (!u || !same(u.hash, await pbkdf(String(body.password || ''), u.salt))) {
          await env.EQ.put(fk, String(fails + 1), { expirationTtl: 900 });
          return out({ error: 'Incorrect email or password.' }, 401);
        }
        await env.EQ.delete(fk);
        return out({ token: await makeToken(env, u), email });
      }

      /* ---------- forgot password: send code ---------- */
      if (path === '/auth/forgot') {
        const u = await env.EQ.get('user:' + email, 'json');
        if (u && !(await env.EQ.get('cool:' + email))) {
          const code = String(crypto.getRandomValues(new Uint32Array(1))[0] % 1000000).padStart(6, '0');
          await env.EQ.put('reset:' + email, JSON.stringify({ h: await sha(code + email + env.SESSION_SECRET), t: 0 }), { expirationTtl: 600 });
          await env.EQ.put('cool:' + email, '1', { expirationTtl: 60 });
          try { await sendCode(env, email, code); } catch (e) { return out({ error: 'We could not send the email right now. Please try again shortly.' }, 502); }
        }
        return out({ ok: true });
      }

      /* ---------- forgot password: verify code + set new password ---------- */
      if (path === '/auth/reset') {
        if (!validPw(body.password)) return out({ error: 'Password must be at least 8 characters.' }, 400);
        const k = 'reset:' + email, r = await env.EQ.get(k, 'json'), bad = { error: 'That code is incorrect or has expired.' };
        if (!r) return out(bad, 400);
        if (r.t >= 5) { await env.EQ.delete(k); return out({ error: 'Too many wrong codes. Please request a new one.' }, 429); }
        if (!same(r.h, await sha(String(body.code || '').trim() + email + env.SESSION_SECRET))) {
          await env.EQ.put(k, JSON.stringify({ h: r.h, t: r.t + 1 }), { expirationTtl: 600 });
          return out(bad, 400);
        }
        const u = await env.EQ.get('user:' + email, 'json');
        if (!u) return out(bad, 400);
        u.salt = rnd(16); u.hash = await pbkdf(body.password, u.salt); u.v = (u.v || 1) + 1;
        await env.EQ.put('user:' + email, JSON.stringify(u));
        await env.EQ.delete(k);
        return out({ token: await makeToken(env, u), email });
      }

      /* ---------- everything below needs a signed-in admin ---------- */
      const me = await whoIs(req, env);
      if (!me) return out({ error: 'Session expired. Please sign in again.' }, 401);

      if (path === '/auth/me') return out({ email: me.email });

      if (path === '/publish') {
        const site = body.site;
        if (!site || !Array.isArray(site.products) || !Array.isArray(site.services)) return out({ error: 'Invalid content.' }, 400);
        for (const p of site.products) {
          const m = typeof p.image === 'string' && p.image.match(/^data:(image\/(?:jpeg|png|webp));base64,(.+)$/);
          if (m) {
            const id = 'img/' + rnd(9).replace(/[^a-zA-Z0-9]/g, 'x');
            const bytes = Uint8Array.from(atob(m[2]), (c) => c.charCodeAt(0));
            await env.EQ.put(id.slice(4), bytes.buffer, { metadata: { type: m[1] } });
            p.image = url.origin + '/' + id; p.placeholder = false;
          }
        }
        site.settings = site.settings || {};
        const warn = await applyMap(site.settings);
        site.publishedAt = new Date().toISOString();
        await env.EQ.put('site', JSON.stringify(site));
        ctx.waitUntil(mirror(env, site).catch(() => {}));
        return out({ ok: true, site, warn });
      }
      return out({ error: 'Not found' }, 404);
    } catch (e) {
      return out({ error: 'Something went wrong. Please try again.' }, 500);
    }
  },
};
