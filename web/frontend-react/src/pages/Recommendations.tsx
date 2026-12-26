import { useLearningLocale } from "@/utils/useLearningLocale";
import { useEffect, useState } from "react";
import { recommendationsApi } from "@/api/recommendations";
import type { Recommendations as Recs } from "@/types";
import { categoryName } from "@/constants/licenses";
import { questionPreview } from "@/utils/learningLocale";
import Navbar from "@/components/Navbar";

/** renderRecommendations + loadRecommendations */
export default function Recommendations() {
  const { lang, label, name, statement } = useLearningLocale();
  const [data, setData] = useState<Recs | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    recommendationsApi.get().then((res) => setData(res.data)).finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div>
        <Navbar />
        <div className="max-w-4xl mx-auto p-4">
          <h1 className="text-2xl font-bold text-white mb-4">{label("Recommandations")}</h1>
          <div className="space-y-4">{[1, 2, 3].map((i) => <div key={i} className="skeleton h-32 rounded-xl" />)}</div>
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div>
        <Navbar />
        <div className="max-w-4xl mx-auto p-4">
          <h1 className="text-2xl font-bold text-white mb-4">{label("Recommandations")}</h1>
          <p className="text-slate-400">{label("Non disponible hors-ligne")}</p>
        </div>
      </div>
    );
  }

  return (
    <div>
      <Navbar />
      <div className="max-w-4xl mx-auto p-4">
        <h1 className="text-2xl font-bold text-white mb-4">{label("Recommandations")}</h1>
        <div className="space-y-4">
          {/* Progression */}
          <div className="bg-slate-800 rounded-xl p-4">
            <h3 className="text-white font-medium mb-3">📈 {label("Progression")}</h3>
            <div className="flex justify-between text-sm mb-1">
              <span className="text-slate-400">{label("Globale")}</span>
              <span className="text-white font-medium">{Math.round(data.progression_percent ?? 0)}%</span>
            </div>
            <div className="w-full bg-slate-700 rounded-full h-3">
              <div className="bg-blue-500 rounded-full h-3 transition-all" style={{ width: `${Math.round(data.progression_percent ?? 0)}%` }} />
            </div>
            <p className="text-sm text-slate-500 mt-2">{label("Prochain palier : {name}", { name: name(data.next_milestone ?? "-") })}</p>
          </div>

          {/* Sujets faibles */}
          <div className="bg-slate-800 rounded-xl p-4">
            <h3 className="text-white font-medium mb-3">{label("🧠 Sujets à travailler")}</h3>
            {(data.weak_topics ?? []).length > 0 ? (
              <div className="space-y-2">
                {data.weak_topics!.map((t, i) => (
                  <div key={i} className="flex justify-between items-center">
                    <span className="text-slate-300">{name(categoryName(t.theme))}</span>
                    <span className="text-red-400 text-sm">{Math.round(t.score ?? 0)}%</span>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-slate-400">{label("Aucun sujet faible détecté")}</p>
            )}
          </div>

          {/* Cartes à réviser */}
          <div className="bg-slate-800 rounded-xl p-4">
            <h3 className="text-white font-medium mb-3">📖 {label("Cartes à réviser")}</h3>
            {(data.due_cards ?? []).length > 0 ? (
              <div className="space-y-2">
                {data.due_cards!.slice(0, 10).map((c) => (
                  <div key={c.question_id} className="bg-slate-700 rounded-lg p-3">
                    <p className="text-white text-sm">{questionPreview(statement({ id: c.question_id, question_fr: c.question_fr ?? "", question_en: c.question_en ?? "" })) || label("Question")}</p>
                    <p className="text-xs text-slate-500 mt-1">{label("Prochaine révision : {date}", { date: c.next_review ? new Date(c.next_review).toLocaleDateString(lang) : label("bientôt") })}</p>
                  </div>
                ))}
                {data.due_cards!.length > 10 && (
                  <p className="text-sm text-slate-500 mt-2">{label("Et {n} autres...", { n: data.due_cards!.length - 10 })}</p>
                )}
              </div>
            ) : (
              <p className="text-slate-400">{label("Tout est à jour ! 🎉")}</p>
            )}
          </div>

          {/* Maîtrise par licence */}
          <div className="bg-slate-800 rounded-xl p-4">
            <h3 className="text-white font-medium mb-3">{label("🎯 Maîtrise par licence")}</h3>
            {(data.mastery_by_license ?? []).length > 0 ? (
              <div className="space-y-2">
                {data.mastery_by_license!.map((m) => (
                  <div key={m.license}>
                    <div className="flex justify-between text-sm mb-1">
                      <span className="text-slate-300">{m.license}</span>
                      <span className="text-white">{Math.round(m.score ?? 0)}%</span>
                    </div>
                    <div className="w-full bg-slate-700 rounded-full h-2">
                      <div className="bg-green-500 rounded-full h-2" style={{ width: `${Math.round(m.score ?? 0)}%` }} />
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-slate-400">{label("Pas encore de données")}</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}