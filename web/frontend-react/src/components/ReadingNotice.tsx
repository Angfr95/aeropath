import { useLearningLocale } from "@/utils/useLearningLocale";

const STYLE = "text-sm text-amber-200 bg-amber-900/30 border border-amber-700/50 rounded-lg px-3 py-2 mb-4";

/** Says that a lesson or question is shown in another language than the reader's. */
export function UntranslatedNotice({ id, part }: { id: string; part: "content" | "question" }) {
  const { label, untranslated } = useLearningLocale();
  return untranslated(id, part)
    ? <p role="note" className={STYLE}>{label("Ce texte n’est pas encore traduit : il s’affiche en anglais.")}</p> : null;
}

/** Says which examination the site prepares for; a reader in French already knows. */
export function ExamScopeNotice() {
  const { label, lang } = useLearningLocale();
  return lang === "fr" ? null
    : <p role="note" className={STYLE}>{label("Ces cours préparent à l’examen européen (EASA), avec les règles françaises là où chaque pays fixe les siennes. Hors d’Europe, vérifiez la réglementation et le format d’examen de votre pays.")}</p>;
}
