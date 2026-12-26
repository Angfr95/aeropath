import { create } from "zustand";
import { apiClient } from "@/api/client";

/** What a translated lesson (title, content) or question (question, options, explanation) may hold. */
export interface TranslatedParts {
  title?: string;
  content?: string;
  question?: string;
  options?: string[];
  explanation?: string;
}
type Part = keyof TranslatedParts;
type Entry = { full: boolean; parts: TranslatedParts };

/** Long texts, fetched only for the lesson or the correction on screen. */
const LONG_PARTS: Part[] = ["content", "explanation"];
const IDS_PER_REQUEST = 500;  // limit of the server

interface TranslationState {
  entries: Record<string, Entry>;
  /**
   * The part of a lesson or question in this language. `undefined` while it is not known yet: reading is
   * enough to have it fetched, with everything else the page reads, and the page is drawn again.
   * A `value` of `undefined` means that it has not been translated.
   */
  read: <P extends Part>(lang: string, id: string, part: P) => { value: TranslatedParts[P] } | undefined;
}

export const useContentTranslations = create<TranslationState>()((set, get) => {
  const requested = new Set<string>();
  let waiting: { lang: string; id: string; full: boolean }[] = [];

  async function fetchBatch(lang: string, full: boolean, ids: string[]) {
    let found: Record<string, TranslatedParts> = {};
    try {
      const { data } = await apiClient.post<{ translations: Record<string, TranslatedParts> }>(`/api/translations/${lang}`, { ids, full });
      found = data.translations ?? {};
    } catch { /* The original text stays readable; the next visit asks again. */ }
    set((state) => {
      const entries = { ...state.entries };
      for (const id of ids) {
        const key = `${lang}/${id}`;
        if (full || !entries[key]?.full) entries[key] = { full, parts: found[id] ?? {} };
      }
      return { entries };
    });
  }

  function flush() {
    const batches = new Map<string, string[]>();
    for (const { lang, id, full } of waiting) {
      const key = `${lang} ${full}`;
      batches.set(key, [...(batches.get(key) ?? []), id]);
    }
    waiting = [];
    for (const [key, ids] of batches) {
      const [lang, full] = key.split(" ");
      for (let i = 0; i < ids.length; i += IDS_PER_REQUEST) void fetchBatch(lang, full === "true", ids.slice(i, i + IDS_PER_REQUEST));
    }
  }

  return {
    entries: {},
    read: (tag, id, part) => {
      const lang = tag.split("-")[0];
      if (lang === "fr" || lang === "en") return undefined;  // sent with the lesson or question itself
      const full = LONG_PARTS.includes(part);
      const entry = get().entries[`${lang}/${id}`];
      if (entry && (entry.full || !full)) return { value: entry.parts[part] };
      const request = `${lang}/${id}/${full}`;
      if (!requested.has(request)) {
        requested.add(request);
        if (!waiting.length) setTimeout(flush, 0);
        waiting.push({ lang, id, full });
      }
      return undefined;
    },
  };
});

/** Usable only if nothing is missing: the place of a choice identifies the answer. */
function complete<T extends string | string[]>(text: T | undefined, original: T): text is T {
  return typeof original === "string" ? typeof text === "string" && text.trim() !== ""
    : Array.isArray(text) && text.length === original.length && text.every((choice) => choice.trim());
}

/** What to show: the reader's language, else English, else French. `missing` tells that no translation exists. */
export function readable<T extends string | string[]>(lang: string, translated: { value: T | undefined } | undefined, fr: T, en: T | undefined) {
  if (translated && complete(translated.value, fr)) return { text: translated.value, lang: lang.split("-")[0], missing: false };
  const missing = translated !== undefined;
  return !lang.startsWith("fr") && complete(en, fr) ? { text: en, lang: "en", missing } : { text: fr, lang: "fr", missing };
}
