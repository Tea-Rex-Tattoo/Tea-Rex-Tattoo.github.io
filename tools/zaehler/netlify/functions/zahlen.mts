import type { Config, Context } from "@netlify/functions"
import { lager, SEITEN, tag } from "../lager.mts"

const n = (z: number) => z.toLocaleString("de-DE")
const plus = (m: Map<string, number>, k: string) => m.set(k, (m.get(k) ?? 0) + 1)

export default async (_req: Request, context: Context) => {
  const geheim = Netlify.env.get("ZAHLEN_SCHLUESSEL")
  if (!geheim || context.params.schluessel !== geheim) return new Response("Nicht gefunden", { status: 404 })

  const tage = new Map<string, number>()
  const seiten = new Map<string, number>()
  let gesamt = 0
  const letzte: string[] = []
  for (let i = 0; i < 14; i++) letzte.push(tag(new Date(Date.now() - i * 864e5)))
  for await (const { blobs } of lager().list({ paginate: true })) {
    for (const { key } of blobs) {
      const [t, s] = key.split("/")
      gesamt++
      plus(tage, t)
      if (letzte.includes(t)) plus(seiten, s)
    }
  }
  const woche = letzte.slice(0, 7).reduce((a, t) => a + (tage.get(t) ?? 0), 0)
  const max = Math.max(1, ...letzte.map((t) => tage.get(t) ?? 0))
  const name = (t: string, i: number) =>
    i === 0 ? "Heute" : i === 1 ? "Gestern"
      : new Date(t + "T12:00:00Z").toLocaleDateString("de-DE", { weekday: "short", day: "numeric", month: "numeric" })
  const zeilen = letzte.map((t, i) => {
    const z = tage.get(t) ?? 0
    return `<tr><th scope="row">${name(t, i)}</th><td class="b"><i style="width:${(z / max) * 100}%"></i></td><td class="z">${n(z)}</td></tr>`
  }).join("")
  const liste = [...seiten].sort((a, b) => b[1] - a[1])
    .map(([s, z]) => `<tr><th scope="row">${(SEITEN[s] ?? "?").replace("&", "&amp;")}</th><td class="z">${n(z)}</td></tr>`).join("")

  const html = `<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Tea-Rex Besuche</title><meta name="theme-color" content="#ff7eb6">
<style>
*{box-sizing:border-box}body{margin:0;background:#ffe3ef;color:#35122f;font:18px/1.45 system-ui,sans-serif}
main{max-width:460px;margin:0 auto;padding:20px 16px 40px}h1{font-size:26px;margin:0 0 16px}h2{font-size:19px;margin:0 0 10px}
section{background:#fff7fb;border:3px solid #35122f;border-radius:18px;box-shadow:4px 4px 0 #35122f;padding:16px;margin:0 0 20px}
.heute b{display:block;font-size:64px;line-height:1.1}.duo{display:flex;gap:28px;margin:12px 0 0}.duo b{display:block;font-size:24px}
table{width:100%;border-collapse:collapse}th{text-align:left;font-weight:400;padding:5px 10px 5px 0;white-space:nowrap}
.z{text-align:right;font-weight:700;padding-left:10px;font-variant-numeric:tabular-nums}.b{width:100%}.b i{display:block;height:14px;border-radius:7px;background:#ff7eb6}
p{margin:0}.klein{font-size:16px}a{color:inherit;text-decoration-color:#ff7eb6;text-decoration-thickness:3px}
</style></head><body><main>
<h1>Tut sich was?</h1>
<section class="heute"><b>${n(tage.get(letzte[0]) ?? 0)}</b>Aufrufe heute
<div class="duo"><span><b>${n(woche)}</b>letzte 7 Tage</span><span><b>${n(gesamt)}</b>insgesamt</span></div></section>
<section><h2>Letzte 14 Tage</h2><table>${zeilen}</table></section>
<section><h2>Welche Seiten (14 Tage)</h2>${liste ? `<table>${liste}</table>` : "<p>Noch keine Aufrufe.</p>"}</section>
<p class="klein">Gezählt werden Seitenaufrufe, nicht Personen. <a href="https://tea-rex-tattoo.github.io/#ohne-mich">Eigene Besuche auf diesem Gerät an- oder abschalten</a></p>
</main></body></html>`
  return new Response(html, {
    headers: {
      "content-type": "text/html; charset=utf-8",
      "cache-control": "no-store",
      "referrer-policy": "no-referrer",
      "x-robots-tag": "noindex, nofollow",
    },
  })
}

export const config: Config = { path: "/zahlen/:schluessel", method: "GET" }
