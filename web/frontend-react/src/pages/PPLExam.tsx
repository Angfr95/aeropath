import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import Navbar from "@/components/Navbar";
import { apiClient } from "@/api/client";
import { EXAM_LICENSES, usePPLExamStore, lessonPath, resultKey, type PPLPaper } from "@/store/pplExamStore";
import { useLearningLocale } from "@/utils/useLearningLocale";
import { renderMarkdown } from "@/utils/renderMarkdown";

export default function PPLExam() {
  const s = usePPLExamStore();
  const { text, choices } = useLearningLocale();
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
    <Link to="/questions" className="text-blue-300">{text("← Questions", "← Questions")}</Link>
    <h1 className="text-2xl font-bold my-4">{professional ? text(`Examen blanc ${s.license}(A)`, `${s.license}(A) practice exam`) : text(`Examen blanc ${s.license}(A) — France`, `${s.license}(A) practice exam — France`)}</h1>
    <p className="text-slate-300 mb-4">{total > 0 && text(`${papers.length} matières · ${total} QCM · `, `${papers.length} subjects · ${total} MCQs · `)}{text("75 % dans chaque matière. Questions originales sur tout le programme ; ", "75% in each subject. Original questions on the whole syllabus; ")}
      {professional ? text("l’inscription à l’examen demande une formation dans un organisme agréé (ATO).", "entering the exam requires training at an approved training organisation (ATO).") : text("l’inscription à l’examen demande une formation en DTO ou ATO.", "entering the exam requires training at a DTO or ATO.")}</p>
    {s.error && <p role="alert" className="text-red-300 mb-4">{text(s.error, "The request failed. Your saved answers are retained; please retry.")}</p>}
    {s.phase === "idle" ? <>
      <div role="group" aria-label={text("Licence préparée", "Licence being prepared")} className="flex flex-wrap gap-2 mb-4">{EXAM_LICENSES.map(license =>
        <button key={license} aria-pressed={s.license === license} disabled={s.busy} onClick={() => s.setLicense(license)} className={`px-4 py-2 rounded-lg border ${s.license === license ? "bg-blue-700 border-white" : "bg-slate-800 border-slate-600"}`}>{license}(A)</button>)}</div>
      <p className="mb-4 text-slate-300">{text("Les corrections apparaissent après la remise de l’épreuve. Une question sans réponse vaut zéro point. Le temps continue si vous quittez la page. Les épreuves peuvent être passées séparément.", "Corrections appear after submitting a paper. Unanswered questions score zero. Time continues if you leave the page. Papers may be taken separately.")}</p>
      {loadError && <p role="alert">{text("Impossible de charger les matières. Rechargez la page.", "Unable to load papers. Reload the page.")}</p>}
      {!papers.length && !loadError && <p role="status">{text("Chargement…", "Loading…")}</p>}
      {allPassed && <p className="text-green-300 mb-4">{text("Toutes les épreuves de cette session sont réussies.", "All the papers in this session have been passed.")}</p>}
      <div className="grid sm:grid-cols-2 gap-3">{papers.map(p => { const done = latest(p.id); return <button disabled={s.busy} key={p.id} onClick={() => void s.start(p.id)} className="text-left p-5 rounded-xl bg-slate-800 border border-slate-600 disabled:opacity-50">
        <strong>{text(p.title_fr, p.title_en)}</strong><p>{p.count} {text("questions", "questions")} · {p.minutes} min</p>
        {done && <p className={done.passed ? "text-green-300" : "text-amber-300"}>{done.correct}/{p.count} — {done.passed ? text("Réussi", "Passed") : text("À retravailler", "Review needed")}</p>}
      </button>; })}</div>
    </> : <>
      <h2 className="text-xl font-semibold mb-3">{text(s.paper?.title_fr, s.paper?.title_en)}</h2>
      {s.phase === "active" && <p className="text-xl mb-4" role="timer">{text("Temps restant", "Time remaining")} : {Math.floor(remaining / 60)}:{String(remaining % 60).padStart(2, "0")}</p>}
      {s.phase === "grading" && <div className="p-4 bg-slate-800 rounded-xl"><p>{text("Épreuve terminée. Préparation des corrections…", "Paper closed. Preparing corrections…")}</p>
        {!s.busy && <button className="bg-blue-600 p-3 rounded mt-3" onClick={() => void s.finish()}>{text("Reprendre la correction", "Resume grading")}</button>}</div>}
      {s.phase === "finished" && score && <div className="p-4 bg-slate-800 rounded-xl mb-4">
        <p className="text-xl">{score.correct}/{score.total} — {score.passed ? text("Épreuve réussie", "Paper passed") : text("Épreuve à retravailler", "Paper needs review")}</p>
        <p>{text("Seuil : 75 %. Le résultat de cette matière ne valide pas les autres.", "Pass mark: 75%. This subject result does not pass the other subjects.")}</p>
        <button className="bg-blue-600 p-3 rounded mt-3" onClick={s.close}>{text("Choisir une autre épreuve", "Choose another paper")}</button>
      </div>}
      {s.phase !== "grading" && q && <>
        <nav aria-label={text("Questions de l’épreuve", "Paper questions")} className="flex gap-2 flex-wrap mb-4">{s.questions.map((item,i) => <button key={item.id} onClick={() => { setIndex(i); setConfirmFinish(false); }} aria-current={i === index ? "step" : undefined} aria-label={`${i+1} — ${s.answers[item.id] ? text("réponse choisie", "answered") : text("sans réponse", "unanswered")}`} className={`w-10 h-10 rounded border ${i === index ? "border-white bg-blue-700" : s.answers[item.id] ? "border-blue-400 bg-slate-700" : "border-slate-600"}`}>{i+1}</button>)}</nav>
        <article className="p-5 rounded-xl bg-slate-800">
          <p className="text-slate-300 mb-3">{index+1}/{s.questions.length}</p>
          <div dangerouslySetInnerHTML={{ __html: renderMarkdown(text(q.question_fr,q.question_en,q.question_es)) }} />
          <div className="grid gap-3 mt-5">{choices(q).map((choice,i) => { const letter=String.fromCharCode(65+i);return <button key={letter} disabled={s.phase !== "active" || now >= s.deadline} aria-pressed={s.answers[q.id] === letter} onClick={() => s.choose(q.id,letter)} className={`text-left rounded p-3 border ${s.answers[q.id] === letter ? "bg-blue-800 border-blue-300" : "bg-slate-700 border-slate-500"}`}>{letter}. {choice}</button>; })}</div>
          {s.phase === "finished" && result && <div className="mt-5 border-t border-slate-600 pt-4">
            <p className={result.correct ? "text-green-300" : "text-amber-300"}>{result.correct ? text("Réponse correcte", "Correct answer") : result.selected ? text("Réponse incorrecte", "Incorrect answer") : text("Sans réponse : 0 point", "Unanswered: 0 points")}</p>
            <p>{text("Bonne réponse : ", "Correct answer: ")}{choices(q)[q.options.findIndex(o => (typeof o === "string" ? o : o.text) === result.correct_answer)] || result.correct_answer}</p>
            <div dangerouslySetInnerHTML={{ __html: renderMarkdown(text(result.explanation_fr,result.explanation_en,result.explanation_es)) }} />
            {lesson && <Link to={lesson} className="inline-block mt-4 text-blue-300 underline">{text("Revoir la leçon", "Review the lesson")}</Link>}
          </div>}
        </article>
        {s.phase === "active" && <div className="my-5">
          <p>{Object.keys(s.answers).length}/{s.questions.length} {text("réponses choisies", "questions answered")}</p>
          {confirmFinish ? <><p className="my-2">{text("Remettre définitivement cette épreuve ? Les réponses manquantes compteront zéro.", "Submit this paper now? Missing answers will score zero.")}</p><button className="bg-green-700 p-3 rounded mr-3" onClick={() => void s.finish()}>{text("Remettre", "Submit")}</button><button onClick={() => setConfirmFinish(false)}>{text("Continuer", "Continue")}</button></> : <button className="bg-green-700 p-3 rounded mt-3" onClick={() => setConfirmFinish(true)}>{text("Terminer l’épreuve", "Finish paper")}</button>}
        </div>}
      </>}
    </>}
  </main></>;
}
