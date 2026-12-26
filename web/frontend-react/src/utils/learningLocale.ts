/** The words of a question, without its picture. */
export function questionPreview(text: string): string {
  return text.replace(/!\[[^\]]*\]\([^)]*\)/g, "").trim();
}
