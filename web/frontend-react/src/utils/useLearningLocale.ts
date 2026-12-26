import { useUIStore } from "@/store/uiStore";
import { readable, useContentTranslations, type TranslatedParts } from "@/store/contentTranslations";
import { translateLabel, type UiText } from "@/i18n";
import type { Lesson, Question } from "@/types";
import { measurementText } from "./measurementSystem";

type Statement = Pick<Question, "id" | "question_fr" | "question_en">;
type Choices = Pick<Question, "id" | "options" | "options_en">;

/** Everything a page shows, in the reader's language and units. */
export function useLearningLocale() {
  const lang = useUIStore((state) => state.currentLang);
  const system = useUIStore((state) => state.measurementSystem);
  const read = useContentTranslations((state) => state.read);
  useContentTranslations((state) => state.entries);  // draw again when translations arrive

  const units = (value: { text: string; lang: string }, exercise = "") => measurementText(value.text, system, lang, value.lang, exercise);
  const statementText = (q: Statement) => readable(lang, read(lang, q.id, "question"), q.question_fr, q.question_en);
  const choiceTexts = (q: Choices) => readable(lang, read(lang, q.id, "options"),
    q.options.map((option) => typeof option === "string" ? option : option.text), q.options_en);
  const exerciseOf = (q: Partial<Statement & Choices>) => [
    q.question_fr !== undefined ? statementText(q as Statement).text : "", ...(q.options ? choiceTexts(q as Choices).text : [])].join("\n");

  return {
    lang,
    label: (text: UiText, values?: Record<string, string | number>) => translateLabel(lang, text, values),
    /** A name made elsewhere (subject, milestone): translated when it is known, unchanged otherwise. */
    name: (text: string) => translateLabel(lang, text),
    title: (lesson: Pick<Lesson, "id" | "title_fr" | "title_en">) =>
      units(readable(lang, read(lang, lesson.id, "title"), lesson.title_fr, lesson.title_en)),
    content: (lesson: Pick<Lesson, "id" | "content_fr" | "content_en">) =>
      units(readable(lang, read(lang, lesson.id, "content"), lesson.content_fr, lesson.content_en)),
    statement: (q: Statement & Partial<Choices>) => units(statementText(q), exerciseOf(q)),
    /** Same places as the original choices: the place is the answer. */
    choices: (q: Choices & Partial<Statement>) => {
      const { text, lang: source } = choiceTexts(q);
      return text.map((choice) => units({ text: choice, lang: source }, exerciseOf(q)));
    },
    explanation: (questionId: string, result: { explanation_fr: string; explanation_en: string }) =>
      units(readable(lang, read(lang, questionId, "explanation"), result.explanation_fr, result.explanation_en)),
    /** The reader's language has no translation of it, so another language is shown. */
    untranslated: (id: string, part: keyof TranslatedParts) => {
      const found = read(lang, id, part);
      return found !== undefined && !found.value?.length;
    },
  };
}
