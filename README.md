# jani-render-probe

Permanent fixture repo used by Jani's automated test harness to verify the
`deploy_backend` (Render) tool against a real, known-good FastAPI app.

Do not delete. `GET /` returns 200 JSON; `GET /health` returns `{"ok": true}`.
