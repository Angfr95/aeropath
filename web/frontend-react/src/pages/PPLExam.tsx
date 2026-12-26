import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import Navbar from "@/components/Navbar";
import { ExamScopeNotice, UntranslatedNotice } from "@/components/ReadingNotice";
import { apiClient } from "@/api/client";
import { EXAM_LICENSES, usePPLExamStore, lessonPath, resultKey, type PPLPaper } from "@/store/pplExamStore";
import { useLearningLocale } from "@/utils/useLearningLocale";
import { renderMarkdown } from "@/utils/renderMarkdown";

export default function PPLExam() {
  const s = usePPLExamStore();
  const { label, name, statement, choices, explanation } = useLearningLocale();
  const [papers, setPapers] = useState<PPLPaper[]>([]);
  const [loadError, setLoadError] = useState(false);
  const [index, setIndex] = useState(0);
  const [now, setNow] = useState(Date.now());
  const [confirmFinish, setConfirmFinish] = useState(false);
  useEffect(() => {
    let current = true; // A slow answer for the previous licence must not replace this one.
    setPapers([]); setLoadError(false);
    apiClient.get<{ papers: PPLPaper[] }>(`/api/${s.license.toLowerCase()}/exam-papers`)
      .then(r => { if (current) setPapers(r.data.papers); }).catch(() => { if (current) setLoadError(true); });
    return () => { current = false; };
  }, [s.license]);
  useEffect(() => { const timer = setInterval(() => setNow(Date.now()), 500); return () => clearInterval(timer); }, []);
  useEffect(() => { if (s.phase === "active" && now >= s.deadline) void s.finish(); }, [now, s.phase, s.deadline, s.finish]);
  useEffect(() => { setIndex(0); setConfirmFinish(false); }, [s.paper?.id, s.deadline]);
  const remaining = Math.max(0, Math.ceil((s.deadline - now) / 1000));
  const q = s.questions[index];
  const result = q && s.results[q.id];
  const lesson = q && lessonPath(q);
  const latest = (id: string) => s.completed[resultKey(s.license, id)];
  const score = s.paper && latest(s.paper.id);
  const professional = s.license !== "PPL" && s.license !== "LAPL";
  const total = papers.reduce((sum, p) => sum + p.count, 0);
  const allPassed = papers.length > 0 && papers.every(p => latest(p.id)?.passed);
  return <><Navbar /><main className="max-w-4xl mx-auto p-4 text-white">
    <Link to="/questions" className="text-blue-300">{label("← Questions")}</Link>
    <h1 className="text-2xl font-bold my-4">{label(professional ? "Examen blanc {licence}(A)" : "Examen blanc {licence}(A) — France", { licence: s.license })}</h1>
    <ExamScopeNotice />
    <p className="text-slate-300 mb-4">{total > 0 && <>{label("{papers} matières · {total} QCM", { papers: papers.length, total })} · </>}{label("75 % dans chaque matière. Questions originales sur tout le programme.")}{" "}
      {label(professional ? "L’inscription à l’examen demande une formation dans un organisme agréé (ATO)." : "L’inscription à l’examen demande une formation dans un organisme déclaré (DTO) ou agréé (ATO).")}</p>
    {s.error && <p role="alert" className="text-red-300 mb-4">{label(s.error)}</p>}
    {s.phase === "idle" ? <>
      <div role="group" aria-label={label("Licence préparée")} className="flex flex-wrap gap-2 mb-4">{EXAM_LICENSES.map(license =>
        <button key={license} aria-pressed={s.license === license} disabled={s.busy} onClick={() => s.setLicense(license)} className={`px-4 py-2 rounded-lg border ${s.license === license ? "bg-blue-700 border-white" : "bg-slate-800 border-slate-600"}`}>{license}(A)</button>)}</div>
      <p className="mb-4 text-slate-300">{label("Les corrections apparaissent après la remise de l’épreuve. Une question sans réponse vaut zéro point. Le temps continue si vous quittez la page. Les épreuves peuvent être passées séparément.")}</p>
      {loadError && <p role="alert">{label("Impossible de charger les matières. Rechargez la page.")}</p>}
      {!papers.length && !loadError && <p role="status">{label("Chargement...")}</p>}
      {allPassed && <p className="text-green-300 mb-4">{label("Toutes les épreuves de cette session sont réussies.")}</p>}
      <div className="grid sm:grid-cols-2 gap-3">{papers.map(p => { const done = latest(p.id); return <button disabled={s.busy} key={p.id} onClick={() => void s.start(p.id)} className="text-left p-5 rounded-xl bg-slate-800 border border-slate-600 disabled:opacity-50">
        <strong>{name(p.title_fr)}</strong><p>{label("{n} questions", { n: p.count })} · {p.minutes} min</p>
        {done && <p className={done.passed ? "text-green-300" : "text-amber-300"}>{done.correct}/{p.count} — {done.passed ? label("Réussi") : label("À retravailler")}</p>}
      </button>; })}</div>
    </> : <>
      <h2 className="text-xl font-semibold mb-3">{name(s.paper?.title_fr ?? "")}</h2>
      {s.phase === "active" && <p className="text-xl mb-4" role="timer">{label("Temps restant : {time}", { time: `${Math.floor(remaining / 60)}:${String(remaining % 60).padStart(2, "0")}` })}</p>}
      {s.phase === "grading" && <div className="p-4 bg-slate-800 rounded-xl"><p>{label("Épreuve terminée. Préparation des corrections…")}</p>
        {!s.busy && <button className="bg-blue-600 p-3 rounded mt-3" onClick={() => void s.finish()}>{label("Reprendre la correction")}</button>}</div>}
      {s.phase === "finished" && score && <div className="p-4 bg-slate-800 rounded-xl mb-4">
        <p className="text-xl">{score.correct}/{score.total} — {score.passed ? label("Épreuve réussie") : label("Épreuve à retravailler")}</p>
        <p>{label("Seuil : 75 %. Le résultat de cette matière ne valide pas les autres.")}</p>
        <button className="bg-blue-600 p-3 rounded mt-3" onClick={s.close}>{label("Choisir une autre épreuve")}</button>
      </div>}
      {s.phase !== "grading" && q && <>
        <nav aria-label={label("Questions de l’épreuve")} className="flex gap-2 flex-wrap mb-4">{s.questions.map((item,i) => <button key={item.id} onClick={() => { setIndex(i); setConfirmFinish(false); }} aria-current={i === index ? "step" : undefined} aria-label={`${i+1} — ${s.answers[item.id] ? label("réponse choisie") : label("sans réponse")}`} className={`w-10 h-10 rounded border ${i === index ? "border-white bg-blue-700" : s.answers[item.id] ? "border-blue-400 bg-slate-700" : "border-slate-600"}`}>{i+1}</button>)}</nav>
        <article className="p-5 rounded-xl bg-slate-800">
          <p className="text-slate-300 mb-3">{index+1}/{s.questions.length}</p>
          <UntranslatedNotice id={q.id} part="question" />
          <div dangerouslySetInnerHTML={{ __html: renderMarkdown(statement(q)) }} />
          <div className="grid gap-3 mt-5">{choices(q).map((choice,i) => { const letter=String.fromCharCode(65+i);return <button key={letter} disabled={s.phase !== "active" || now >= s.deadline} aria-pressed={s.answers[q.id] === letter} onClick={() => s.choose(q.id,letter)} className={`text-left rounded p-3 border ${s.answers[q.id] === letter ? "bg-blue-800 border-blue-300" : "bg-slate-700 border-slate-500"}`}>{letter}. {choice}</button>; })}</div>
          {s.phase === "finished" && result && <div className="mt-5 border-t border-slate-600 pt-4">
            <p className={result.correct ? "text-green-300" : "text-amber-300"}>{result.correct ? label("Réponse correcte") : result.selected ? label("Réponse incorrecte") : label("Sans réponse : 0 point")}</p>
            <p>{label("Réponse correcte : {answer}", { answer: choices(q)[q.options.findIndex(o => (typeof o === "string" ? o : o.text) === result.correct_answer)] || result.correct_answer })}</p>
            <div dangerouslySetInnerHTML={{ __html: renderMarkdown(explanation(q.id, result)) }} />
            {lesson && <Link to={lesson} className="inline-block mt-4 text-blue-300 underline">{label("Revoir la leçon")}</Link>}
          </div>}
        </article>
        {s.phase === "active" && <div className="my-5">
          <p>{label("{n}/{total} réponses choisies", { n: Object.keys(s.answers).length, total: s.questions.length })}</p>
          {confirmFinish ? <><p className="my-2">{label("Remettre définitivement cette épreuve ? Les réponses manquantes compteront zéro.")}</p><button className="bg-green-700 p-3 rounded mr-3" onClick={() => void s.finish()}>{label("Remettre")}</button><button onClick={() => setConfirmFinish(false)}>{label("Continuer")}</button></> : <button className="bg-green-700 p-3 rounded mt-3" onClick={() => setConfirmFinish(true)}>{label("Terminer l’épreuve")}</button>}
        </div>}
      </>}
    </>}
  </main></>;
}
