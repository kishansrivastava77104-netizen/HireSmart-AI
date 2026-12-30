# Architecture Notes

Rough plan for how the pieces will fit together once everything is built:

```mermaid
flowchart LR
  UI[Streamlit] --> API[FastAPI]
  API --> S[Services]
  S --> P[Resume and JD parsing]
  P --> A[Strip PII / protected fields]
  A --> M[ML scoring]
  S --> DB[(SQLite / PostgreSQL)]
  S -.optional.-> LLM[LLM provider]
```

Right now only the FastAPI skeleton, `/health` endpoint, and a basic Streamlit check are wired up.
