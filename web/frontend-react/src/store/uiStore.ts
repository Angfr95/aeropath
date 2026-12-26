import { validMeasurementSystem, type MeasurementSystem } from "@/utils/measurementSystem";
import { create } from "zustand";
import type { Toast, ToastType } from "@/types";
import { resolveLanguage, startingPreferences } from "@/constants/languages";

// ---------------------------------------------------------------------------
// Types internes
// ---------------------------------------------------------------------------
interface UIState {
  // langue
  currentLang: string;
  measurementSystem: MeasurementSystem;
  setMeasurementSystem: (system: MeasurementSystem) => void;

  // toasts
  toasts: Toast[];

  // actions
  setLang: (lang: string) => void;
  addToast: (message: string, type?: ToastType, durationMs?: number) => void;
  dismissToast: (id: string) => void;
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------
let toastCounter = 0;

function generateToastId(): string {
  toastCounter++;
  return `toast-${Date.now()}-${toastCounter}`;
}

// ---------------------------------------------------------------------------
// Store
// ---------------------------------------------------------------------------
const start = startingPreferences(
  { lang: localStorage.getItem("aeropath_lang"), units: localStorage.getItem("aeropath_units") },
  navigator.languages ?? [],
);

export const useUIStore = create<UIState>()((set) => ({
  currentLang: start.lang,
  measurementSystem: start.units,
  setMeasurementSystem: (system) => {
    localStorage.setItem("aeropath_units", system);
    set({ measurementSystem: system });
  },
  toasts: [],

  // ---- setLang -------------------------------------------------------------
  setLang: (lang) => {
    localStorage.setItem("aeropath_lang", lang);
    // Units follow the language until the reader picks some.
    const units = validMeasurementSystem(localStorage.getItem("aeropath_units")) ? undefined : resolveLanguage(lang)?.units;
    set({ currentLang: lang, ...(units && { measurementSystem: units }) });
  },

  // ---- addToast ------------------------------------------------------------
  addToast: (message, type = "info", durationMs = 3_000) => {
    const id = generateToastId();
    const toast: Toast = { id, message, type, durationMs };
    set((s) => ({ toasts: [...s.toasts, toast] }));

    // auto-dismiss
    setTimeout(() => {
      set((s) => ({ toasts: s.toasts.filter((t) => t.id !== id) }));
    }, durationMs);
  },

  // ---- dismissToast --------------------------------------------------------
  dismissToast: (id) => {
    set((s) => ({ toasts: s.toasts.filter((t) => t.id !== id) }));
  },
}));