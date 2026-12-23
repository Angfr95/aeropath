const PARAGRAPH = '<p class="text-slate-300 mb-3 leading-relaxed">';

// Header row, separator row, then at least one data row, each between pipes.
const TABLE = /\n*^(\|.+\|)[ \t]*\n(\|(?:[ \t]*:?-+:?[ \t]*\|)+)[ \t]*((?:\n\|.+\|[ \t]*)+)$\n*/gm;

const tableCells = (row: string) => row.trim().slice(1, -1).split("|").map((cell) => cell.trim());

/** Builds a data table; cells arrive already escaped and formatted. */
function renderTable(header: string, separator: string, rows: string): string {
  const alignments = tableCells(separator).map((cell) => (cell.endsWith(":") ? "text-right" : "text-left"));
  const cell = (tag: string, kind: string, value: string, column: number) =>
    `<${tag} class="${alignments[column] ?? "text-left"} ${kind}">${value}</${tag.split(" ")[0]}>`;
  const headings = tableCells(header)
    .map((value, column) => cell('th scope="col"', "px-3 py-2 font-bold text-white border-b border-slate-600", value, column)).join("");
  const body = rows.trim().split("\n")
    .map((row) => `<tr>${tableCells(row).map((value, column) => cell("td", "px-3 py-2 text-slate-300 border-b border-slate-700", value, column)).join("")}</tr>`).join("");
  return `<div class="overflow-x-auto my-4"><table class="w-full text-sm border-collapse"><thead><tr>${headings}</tr></thead><tbody>${body}</tbody></table></div>`;
}

/** The picture opens alone in a new tab, where a phone can zoom; an exam in progress stays untouched. */
function renderIllustration(src: string, alt: string): string {
  return `<a href="${src}" target="_blank" rel="noopener" class="block my-6 rounded-xl cursor-zoom-in focus-visible:outline focus-visible:outline-2 focus-visible:outline-blue-400">`
    + `<img src="${src}" alt="${alt}" loading="lazy" class="w-full h-auto rounded-xl" />`
    + `<span aria-hidden="true" class="block text-right text-xl leading-none text-slate-400 mt-1">⤢</span></a>`;  // below the picture: on it, it hid a value of the scale
}

export function renderMarkdown(text: string): string {
  if (!text) return "";
  let html = text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
  // Keep links and local illustrations out of the formatting replacements.
  // Raw HTML remains escaped; images may only use our illustration directory.
  const embeds: string[] = [];
  const attribute = (value: string) => value.replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  const embed = (value: string) => {
    const token = `%AEROPATH_EMBED_${embeds.length}%`;
    embeds.push(value);
    return token;
  };
  html = html.replace(/!\[([^\]\n]*)\]\((\/illustrations\/[a-zA-Z0-9/_-]+\.svg)\)/g,
    (_, alt: string, src: string) => embed(renderIllustration(src, attribute(alt))));
  html = html.replace(/\[([^\]\n]+)\]\((https:\/\/[^\s"'<>\\()]+)\)/g,
    (_, label: string, href: string) => embed(`<a href="${attribute(href)}" class="text-blue-400 underline hover:text-blue-300">${label}</a>`));
  html = html.replace(/^### (.+)$/gm, '<h3 class="text-lg font-bold text-white mt-4 mb-2">$1</h3>');
  html = html.replace(/^## (.+)$/gm, '<h2 class="text-xl font-bold text-white mt-5 mb-2">$1</h2>');
  html = html.replace(/^# (.+)$/gm, '<h1 class="text-2xl font-bold text-white mt-6 mb-3">$1</h1>');
  html = html.replace(/\*\*(.+?)\*\*/g, '<strong class="text-white font-bold">$1</strong>');
  html = html.replace(/\*(.+?)\*/g, '<em class="text-slate-200 italic">$1</em>');
  html = html.replace(/^- (.+)$/gm, '<li class="text-slate-300 ml-4 list-disc">$1</li>');
  html = html.replace(/^\d+\. (.+)$/gm, '<li class="text-slate-300 ml-4 list-decimal">$1</li>');
  // A table cannot live inside a paragraph: it stands alone, then loses its wrapper.
  const tables: string[] = [];
  html = html.replace(TABLE, (match: string, header: string, separator: string, rows: string, offset: number, whole: string) => {
    tables.push(renderTable(header, separator, rows));
    const before = offset > 0 ? "\n\n" : "";
    const after = offset + match.length < whole.length ? "\n\n" : "";
    return `${before}%AEROPATH_TABLE_${tables.length - 1}%${after}`;
  });
  html = PARAGRAPH + html.replace(/\n\n/g, `</p>${PARAGRAPH}`) + "</p>";
  html = html.replace(/<p class="[^"]*">%AEROPATH_TABLE_(\d+)%<\/p>/g, (token, index: string) => tables[Number(index)] ?? token);
  return html.replace(/%AEROPATH_EMBED_(\d+)%/g, (token, index: string) => embeds[Number(index)] ?? token);
}
