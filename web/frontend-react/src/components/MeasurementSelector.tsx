import { useUIStore } from "@/store/uiStore";
import type { UiText } from "@/i18n";
import { MEASUREMENT_SYSTEMS, validMeasurementSystem, type MeasurementSystem } from "@/utils/measurementSystem";
import { useLearningLocale } from "@/utils/useLearningLocale";

const NAMES: Record<MeasurementSystem, UiText> = {
  metric: "Métrique · kg, L, m",
  us: "États-Unis · lb, US gal, mi",
  imperial: "Royaume-Uni · lb, imp gal, mi",
  aviation_metric: "Tout métrique · m, km, km/h",
};

export default function MeasurementSelector() {
  const { label } = useLearningLocale();
  const system = useUIStore((state) => state.measurementSystem);
  const setSystem = useUIStore((state) => state.setMeasurementSystem);
  return (
    <label className="flex flex-col gap-0.5 text-xs text-slate-400 min-w-0">
      <span>{label("Système d’unités")}</span>
      <select aria-label={label("Système d’unités")} value={system} onChange={(event) => setSystem(validMeasurementSystem(event.target.value) ?? "metric")}
        className="bg-slate-800 text-slate-200 border border-slate-600 rounded-lg px-2 py-1.5 max-w-full">
        {MEASUREMENT_SYSTEMS.map((name) => <option key={name} value={name}>{label(NAMES[name])}</option>)}
      </select>
    </label>
  );
}
