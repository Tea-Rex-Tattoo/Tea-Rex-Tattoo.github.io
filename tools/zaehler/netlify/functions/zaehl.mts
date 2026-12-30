import type { Config } from "@netlify/functions"
import { lager, SEITEN, tag } from "../lager.mts"

export default async (req: Request) => {
  if (req.headers.get("origin") !== "https://tea-rex-tattoo.github.io") return new Response(null, { status: 403 })
  const seite = (await req.text()).slice(0, 40)
  if (!Object.hasOwn(SEITEN, seite)) return new Response(null, { status: 400 })
  await lager().set(`${tag(new Date())}/${seite}/${crypto.randomUUID()}`, "1")
  return new Response(null, { status: 204 })
}

export const config: Config = {
  path: "/z",
  method: "POST",
  // Schutz vor Dauerfeuer, damit das gemeinsame Netlify-Kontingent nicht leerläuft
  rateLimit: { action: "rate_limit", aggregateBy: ["ip", "domain"], windowSize: 60, windowLimit: 40 },
}
