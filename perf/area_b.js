// Lab 9.1. Aísla la búsqueda a cinco llegadas por segundo y reutiliza
// el escenario del catálogo. Aplica el umbral de p95 de 300 ms del área B.

// Lab 9.1 · Área B · Carga aislada sobre la búsqueda del catálogo.
// Uso: k6 run perf/area_b.js
import { buscar, options as catalogo } from './catalogo.js';

export { buscar };

export const options = {
  summaryTrendStats: catalogo.summaryTrendStats,
  scenarios: { buscar: catalogo.scenarios.buscar },
  thresholds: {
    http_req_failed: catalogo.thresholds.http_req_failed,
    'http_req_duration{endpoint:busqueda}': ['p(95)<300'],
  },
};
