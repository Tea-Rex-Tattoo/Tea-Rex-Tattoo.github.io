import { getStore } from "@netlify/blobs"

// Jeder Aufruf ist ein eigener leerer Eintrag "JJJJ-MM-TT/seite/zufall".
// So gehen auch bei gleichzeitigen Aufrufen keine Zählungen verloren.
export const lager = () =>
  getStore({ name: "aufrufe", region: "eu-central-1", consistency: "strong" })

export const SEITEN: Record<string, string> = {
  index: "Start",
  flash: "Flash",
  gestochen: "Gestochen",
  modelle: "Modelle",
  anfrage: "Anfrage",
  preise: "Preise & Ablauf",
  gutschein: "Gutschein",
  faq: "FAQ",
  kontakt: "Kontakt",
  nachsorge: "Nachsorge",
  impressum: "Impressum",
  datenschutz: "Datenschutz",
}

export const tag = (d: Date) => d.toLocaleDateString("sv-SE", { timeZone: "Europe/Berlin" })
