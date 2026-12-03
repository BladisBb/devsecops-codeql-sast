## Flujo de detección y remediación con CodeQL

```mermaid
flowchart TD
    A[Código vulnerable en GitHub] --> B[Push o pull request a main]
    B --> C[Se dispara codeql.yml]
    C --> D[CodeQL analiza: init y analyze]
    D --> E[Alertas en Code scanning]
    E --> F[Interpretar alerta: CWE y ruta]
    F --> G[Remediar y subir pull request]
    G --> H[CodeQL vuelve a analizar]
    H --> I{¿Quedan alertas?}
    I -- Sí --> F
    I -- No --> J[Alertas cerradas]
```
