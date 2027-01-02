"""LIVE since 30 Dec 2026. Owner: "yes fix it and make it live". When the marker returns scores but no feedback points, it asks once more.
The first scores are kept if the second try fails or is slow. Run: python3 -I docs/drafts/retry-feedback.py <site>"""
import sys, re, json, pathlib
R = pathlib.Path(sys.argv[1])
p = R / 'api/_public.js'; s = p.read_text()
old = "  out.feedback = (Array.isArray(out.feedback) ? out.feedback : []).slice(0, 5)"
assert s.count(old) == 1 and 'exports.mark' not in s
s = s.replace(old, "  out.feedback = (Array.isArray(out.feedback) ? out.feedback : []).filter(f => String(f).trim()).slice(0, 5)")
a = "exports.deny = (res, status) => {"
assert s.count(a) == 1
s = s.replace(a, """// Marks an answer. When the scores come back without any feedback, asks once more; the first scores are kept if that fails.
exports.mark = async (client, params, n) => {
  const start = Date.now(), first = exports.reply(await client.beta.messages.create(params), n);
  if (!first || first.feedback.length || Date.now() - start > 25000) return first;
  try {
    const again = exports.reply(await client.beta.messages.create(params, { timeout: 25000, maxRetries: 0 }), n);
    return again && again.feedback.length ? again : first;
  } catch (e) { return first; }
};

""" + a)
p.write_text(s)
for x in ('ielts', 'pte', 'celpip', 'french'):
    p = R / f'api/{x}-score.js'; s = p.read_text()
    s, n = re.subn(r"const msg = await client\.beta\.messages\.create\(\{(.*?)\n    \}\);\n    const out = open\.reply\(msg, (\w+)\.length\);",
                   lambda m: "const out = await open.mark(client, {" + m[1] + "\n    }, " + m[2] + ".length);", s, flags=re.S)
    assert n == 1 and not re.search(r'\bmsg\b', s), x
    p.write_text(s)
p = R / 'vercel.json'; s = p.read_text(); assert '"functions"' not in s and '"builds"' not in s
s = s.replace('{', '{\n  "functions": { "api/*-score.js": { "maxDuration": 60 } },', 1); json.loads(s); p.write_text(s)
print('marker asks again when feedback is missing')
