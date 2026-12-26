export const MEASUREMENT_SYSTEMS = ["metric", "us", "imperial", "aviation_metric"] as const;
/** "metric" is the text as written: metric for loads and lengths, ft, NM and kt in flight.
 *  "aviation_metric" also turns heights, distances and speeds into m, km and km/h, as in China. */
export type MeasurementSystem = (typeof MEASUREMENT_SYSTEMS)[number];

export function validMeasurementSystem(value: string | null): MeasurementSystem | undefined {
  return MEASUREMENT_SYSTEMS.find((system) => system === value);
}

// Exact definitions of the units.
const POUND = 0.45359237, FOOT = 0.3048, MILE = 1.609344, NAUTICAL_MILE = 1.852, INCH_OF_MERCURY = 33.8638866667;

/** Written unit → [factor, unit of the reader]. */
type Conversions = Record<string, [number, string]>;

const customary = (litresPerGallon: number, gallon: string): Conversions => ({
  "kg·m": [1 / (POUND * FOOT), "lb·ft"],
  "kg⋅m": [1 / (POUND * FOOT), "lb·ft"],
  "kg": [1 / POUND, "lb"],
  "L/h": [1 / litresPerGallon, `${gallon}/h`],
  "L": [1 / litresPerGallon, gallon],
  "km/h": [1 / MILE, "mph"],
  "km": [1 / MILE, "mi"],
  "cm": [1 / 2.54, "in"],
  "m": [1 / FOOT, "ft"],
});

const CONVERSIONS: Record<MeasurementSystem, Conversions> = {
  metric: {},
  us: { ...customary(3.785411784, "US gal"), "hPa": [1 / INCH_OF_MERCURY, "inHg"] },
  imperial: customary(4.54609, "imp gal"),  // the UK sets its altimeters in hPa
  aviation_metric: {
    "ft/min": [FOOT / 60, "m/s"],
    "ft": [FOOT, "m"],
    "NM": [NAUTICAL_MILE, "km"],
    "kt": [NAUTICAL_MILE, "km/h"],
    "inHg": [INCH_OF_MERCURY, "hPa"],
    "lb": [POUND, "kg"],
  },
};

const escaped = (text: string) => text.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&");
const NUMBER = "\\d[\\d.,\\s]*";
const ABOUT = "\\s*[(=≈≃/]+\\s*(?:≈|=|environ|about|soit|约|unos|circa|etwa)?\\s*";

function quantity(raw: string, sourceLang: string): number {
  const compact = raw.replace(/[ \u00a0\u202f]/g, "").replace("−", "-");
  const pointDecimal = sourceLang.startsWith("en") || sourceLang.startsWith("zh");
  return Number(pointDecimal ? compact.replace(/,(?=\d{3}(?:\D|$))/g, "")
    : compact.replace(/\.(?=\d{3}(?:\D|$))/g, "").replace(",", "."));
}

/** Calls `use` for every value to convert, outside links and code, and puts its answer in the text. */
function convert(text: string, system: MeasurementSystem, lang: string, sourceLang: string, avoid: string,
  use: (original: string, equivalent: string) => string): string {
  const table = CONVERSIONS[system];
  const units = Object.keys(table).sort((a, b) => b.length - a.length);
  if (!units.length) return text;
  // An equivalent more precise than its source would mislead; altimeter settings keep their two decimals.
  // Thousands are written as in the lessons: 1,500 in English, 1500 in Chinese, 1 500 elsewhere.
  const thousands = lang.startsWith("en") ? "," : lang.startsWith("zh") ? "" : "\u202f";
  const written = (value: number, unit: string) => new Intl.NumberFormat(lang, {
    maximumFractionDigits: unit === "inHg" || Math.abs(value) < 10 ? 2 : Math.abs(value) < 100 ? 1 : 0,
  }).formatToParts(value).map((part) => part.type === "group" ? thousands : part.value).join("");
  const measure = new RegExp(`(?<![\\w.,])([-−]?\\d+(?:[ \\u00a0\\u202f]\\d{3})*(?:[.,]\\d+)*?)\\s*(${units.map(escaped).join("|")})(?![\\w/²³·⋅])`, "g");
  return text.split(/(\]\([^\n)]*\)|`[^`]*`)/g).map((part) => {
    if (part.startsWith("](") || part.startsWith("`")) return part;
    return part.replace(measure, (original: string, raw: string, unit: string, offset: number) => {
      const [factor, target] = table[unit];
      const value = quantity(raw, sourceLang);
      const same = escaped(target);
      const beside = new RegExp(`^${ABOUT}${NUMBER}\\s*${same}(?![a-zA-Z])`).test(part.slice(offset + original.length))
        || new RegExp(`\\d\\s*${same}${ABOUT}$`).test(part.slice(0, offset));
      if (!Number.isFinite(value) || beside || new RegExp(`\\d\\s*${same}(?![\\w/²³])`).test(avoid)) return original;
      return use(original, `${written(value * factor, target)} ${target}`);
    });
  }).join("");
}

/**
 * The text with its equivalents in the reader's units. Original values stay visible, so rounding never
 * changes an exercise, a published value or its answer. `avoid` is the whole exercise the text belongs to:
 * a unit it already uses is never added, since the conversion may be what the exercise asks for.
 */
export function measurementText(text: string, system: MeasurementSystem, lang: string, sourceLang = lang, avoid = ""): string {
  if (system === "metric") return text;
  return convert(text, system, lang, sourceLang, avoid, (original, equivalent) => `${original} (≈ ${equivalent})`)
    .replace(/(!\[[^\]\n]*\]\()\/illustrations\/((?:[a-z]{2}\/)?[a-zA-Z0-9_-]+\.svg\))/g, `$1/illustrations/units/${system}/$2`);
}

/** The equivalents alone, for the caption of a picture. */
export function equivalents(text: string, system: MeasurementSystem, lang: string): string[] {
  const found: string[] = [];
  convert(text, system, lang, lang, "", (original, equivalent) => {
    found.push(`${original} ≈ ${equivalent}`);
    return original;
  });
  return found;
}
