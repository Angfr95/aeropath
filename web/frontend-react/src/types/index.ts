// ======================== TYPES PARTAGÉS AEROPATH ========================

// ---------- Auth ----------
export interface User {
  id: string;
  email: string;
  lang: string;
  created_at: string;
}

export interface AuthResponse {
  message: string;
  user: User;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export interface RegisterPayload {
  email: string;
  password: string;
}

// ---------- Licence & Catégorie ----------
export type License = "PPL" | "LAPL" | "CPL" | "ATPL" | "IR";

export type Category =
  | "meteorology"
  | "navigation"
  | "airlaw"
  | "aircraft_general"
  | "performance"
  | "human_performance"
  | "operational_procedures"
  | "communications"
  | "principles_of_flight"
  | "flight_planning"
  | "instrumentation"
  | "emergency"
  | "mass_and_balance"
  | "radio_procedure";

export interface LicenseInfo {
  id: License;
  label: string;
  icon: string;   // emoji UTF-8
  desc: string;
}

export interface CategoryInfo {
  id: Category;
  label: string;
  icon: string;   // emoji UTF-8
}

// ---------- Question ----------
export interface QuestionOption {
  letter: string; // A, B, C, D
  text: string;
}

export interface Question {
  id: string;
  lesson_id?: string;
  question_fr: string;
  question_en: string;
  question_es?: string;
  options: string[] | QuestionOption[];
  options_en?: string[];
  options_es?: string[];
  answer_key?: string;          // back-end only
  explanation_fr: string;
  explanation_en: string;
  explanation_es?: string;
  license: License;
  category: Category;
  theme: string;
  subtopic: string;
  difficulty: number;
  reference: string;
}

export interface AnswerResult {
  correct: boolean;
  correct_answer: string;
  explanation_fr: string;
  explanation_en: string;
  explanation_es?: string;
}

export interface QuizFeedback {
  correct: boolean;
  correct_answer: string;
  selected_answer: string;
  explanation_fr: string;
  explanation_en: string;
  explanation_es?: string;
}

// ---------- Leçon ----------
export interface Lesson {
  id: string;
  title_fr: string;
  title_en: string;
  title_es?: string;
  content_fr: string;
  content_en: string;
  content_es?: string;
  license: License;
  category: Category;
  theme: string;
  difficulty: number;
  order_index: number;
}

// ---------- Historique ----------
export interface HistoryEntry {
  id: string;
  question_id: string;
  question_fr: string;
  question_en: string;
  question_es?: string;
  answer: string;
  was_correct: boolean;
  license: License;
  category: Category;
  theme: string;
  difficulty: number;
  answered_at: string;
}

// ---------- Statistiques ----------
export interface UserStats {
  // JSON de GET /api/stats (domain.StudentStats)
  total_questions: number; // questions répondues
  correct_answers: number;
  wrong_answers: number;
  success_rate: number;
  current_level: number;
}

export interface AdminStats {
  // JSON de GET /api/admin/stats (AdminStatsHandler)
  students: number;
  questions: number;
  answers: number;
}

// ---------- Recommandations ----------
export interface WeakTopic {
  theme: string;
  score: number;      // 0–100
  priority: "high" | "medium" | "low";
}

export interface DueCard {
  question_id: string;
  question_fr: string;
  question_en: string;
  question_es?: string;
  next_review: string;   // ISO 8601
  interval_days: number;
}

export interface MasteryByLicense {
  license: License;
  score: number;          // 0–100
}

export interface Recommendations {
  progression_percent: number;          // 0–100
  weak_topics: WeakTopic[];
  due_cards: DueCard[];
  next_milestone: string;
  mastery_by_license: MasteryByLicense[];
}

// ---------- État du quiz (machine d'état) ----------
export type QuizPhase = "idle" | "active" | "feedback" | "finished";

export interface QuizState {
  phase: QuizPhase;
  questions: Question[];
  currentIndex: number;
  score: number;
  feedback: QuizFeedback | null;
}

// ---------- API pagination ----------
export interface PaginatedResponse<T> {
  data: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

// ---------- Toast ----------
export type ToastType = "info" | "success" | "error";

export interface Toast {
  id: string;
  message: string;
  type: ToastType;
  durationMs?: number;
}

// ---------- Langue ----------
export interface SupportedLanguage {
  code: string;
  label: string;
  flag: string;   // emoji UTF-8
}

// ---------- Offline ----------
export interface PendingAnswer {
  id?: number;
  question_id: string;
  answer: string;
  token: string;
  timestamp: number;
}
