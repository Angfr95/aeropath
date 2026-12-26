import { de } from "./de";
import { en } from "./en";
import { es } from "./es";
import { it } from "./it";
import { zh } from "./zh";

/** An interface text, named by its French wording. A text absent from a dictionary does not compile. */
export type UiText = keyof typeof en;
export type Dictionary = Record<UiText, string>;

export const DICTIONARIES: Record<string, Dictionary> = { en, es, zh, de, it };

/** The text in the reader's language, with its {blanks} filled in; French, or an unknown text, stays as it is. */
export function translateLabel(lang: string, text: string, values: Record<string, string | number> = {}): string {
  const translated = DICTIONARIES[lang.split("-")[0]]?.[text as UiText] ?? text;
  return translated.replace(/\{(\w+)\}/g, (blank, name: string) => String(values[name] ?? blank));
}
