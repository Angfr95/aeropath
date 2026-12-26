import { useLearningLocale } from "@/utils/useLearningLocale";
import { useEffect, useState } from "react";
import { statsApi } from "@/api/stats";
import type { UserStats, AdminStats } from "@/types";
import type { UiText } from "@/i18n";
import Navbar from "@/components/Navbar";

const USER_STATS: Record<keyof UserStats, UiText> = {
  total_questions: "Questions répondues",
  correct_answers: "Bonnes réponses",
  wrong_answers: "Mauvaises réponses",
  success_rate: "Taux de réussite",
  current_level: "Niveau actuel",
};

/** renderStats + loadStats */
export default function Stats() {
  const { label } = useLearningLocale();
  const [userStats, setUserStats] = useState<UserStats | null>(null);
  const [adminStats, setAdminStats] = useState<AdminStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    (async () => {
      const [u, a] = await Promise.all([
        statsApi.user().catch(() => null),
        statsApi.admin().catch(() => null),
      ]);
      if (u) setUserStats(u.data);
      if (a) setAdminStats(a.data);
      setLoading(false);
    })();
  }, []);

  if (loading) {
    return (
      <div>
        <Navbar />
        <div className="max-w-4xl mx-auto p-4">
          <h1 className="text-2xl font-bold text-white mb-4">{label("Statistiques")}</h1>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {[1, 2].map((i) => <div key={i} className="skeleton h-48 rounded-xl" />)}
          </div>
        </div>
      </div>
    );
  }

  return (
    <div>
      <Navbar />
      <div className="max-w-4xl mx-auto p-4">
        <h1 className="text-2xl font-bold text-white mb-4">{label("Statistiques")}</h1>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-slate-800 rounded-xl p-4">
            <h3 className="text-white font-medium mb-3">{label("📊 Mes statistiques")}</h3>
            {userStats ? (
              <div className="space-y-2 text-sm">
                {Object.entries(userStats).map(([k, v]) => (
                  <div key={k} className="flex justify-between">
                    <span className="text-slate-400">{k in USER_STATS ? label(USER_STATS[k as keyof UserStats]) : k}</span>
                    <span className="text-white">{typeof v === "number" ? v : String(v)}</span>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-slate-400">{label("Non disponible")}</p>
            )}
          </div>
          {adminStats && (
            <div className="bg-slate-800 rounded-xl p-4">
              <h3 className="text-white font-medium mb-3">{label("🌍 Global")}</h3>
              <div className="space-y-2 text-sm">
                <div className="flex justify-between">
                  <span className="text-slate-400">{label("Étudiants")}</span>
                  <span className="text-white">{adminStats.students ?? 0}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-slate-400">{label("Questions")}</span>
                  <span className="text-white">{adminStats.questions ?? 0}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-slate-400">{label("Réponses")}</span>
                  <span className="text-white">{adminStats.answers ?? 0}</span>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}