import { validMeasurementSystem, type MeasurementSystem } from "@/utils/measurementSystem";

export interface Language {
  code: string;
  label: string;
  flag: string;
  /** Units its readers expect, until they choose others. */
  units: MeasurementSystem;
}

/** Adding a language: one line here, one dictionary in src/i18n, one folder in content/i18n. */
export const LANGUAGES: Language[] = [
  { code: "fr",    label: "Français",     flag: "🇫🇷", units: "metric" },
  { code: "en-GB", label: "English (UK)", flag: "🇬🇧", units: "imperial" },
  { code: "en-US", label: "English (US)", flag: "🇺🇸", units: "us" },
  { code: "es",    label: "Español",      flag: "🇪🇸", units: "metric" },
  { code: "zh",    label: "简体中文",      flag: "🇨🇳", units: "aviation_metric" },
  { code: "de",    label: "Deutsch",      flag: "🇩🇪", units: "metric" },
  { code: "it",    label: "Italiano",     flag: "🇮🇹", units: "metric" },
];

const REGION_UNITS: Record<string, MeasurementSystem> = { US: "us", GB: "imperial", CN: "aviation_metric" };

/** The language itself, else another one with the same root: "en" and "en-AU" give English. */
export function resolveLanguage(tag: string | null | undefined): Language | undefined {
  if (!tag) return undefined;
  return LANGUAGES.find(({ code }) => code === tag)
    ?? LANGUAGES.find(({ code }) => code.split("-")[0] === tag.split("-")[0]);
}

/** Language and units to open the site with: the saved choices, else what the browser says of its reader. */
export function startingPreferences(saved: { lang: string | null; units: string | null }, browser: readonly string[]) {
  const spoken = browser.find((tag) => resolveLanguage(tag));
  const chosen = resolveLanguage(saved.lang);
  const language = chosen ?? resolveLanguage(spoken) ?? resolveLanguage(browser.length ? "en" : "fr")!;
  const region = chosen ? undefined : spoken?.match(/-([A-Z]{2})$/)?.[1];
  return {
    lang: language.code,
    units: validMeasurementSystem(saved.units)
      ?? (region ? REGION_UNITS[region] ?? "metric" : language.units),
  };
}
