# AI Agent Protocol for Program.md Generation (Spec-Compliance: 1.0)

This spec defines the structural and logical standards for producing executable `program.md` files for the **naim** engine and **nokta** UI.

---

## 1. IDENTITY

The **Program.md Protocol** establishes a deterministic Markdown-based DSL (Domain Specific Language) for application state definition and navigation. It transforms high-level application concepts into a functional, machine-interpretable structure. 

The protocol targets AI agents (like Claude or Antigravity) responsible for generating app specs that can be directly executed by a mobile engine. It differentiates between informational content (plain text) and interactive logic (actions and triggers). It uses a rigid hierarchy to ensure consistency across different application types, from productivity tools to interactive games.

**Nokta Metaphor:**
- **Dot:** A raw application idea.
- **Line:** The structural skeleton (H1/H2).
- **Paragraph:** The detailed node data and logic.
- **Page:** A complete, protocol-compliant `program.md` ready for the naim engine.

---

## 2. NON-GOALS

- **General Formatting** — This protocol does not govern aesthetic Markdown styling beyond structural headers.
- **External API Management** — It defined local state/logic; external sync is handled by the engine shell.
- **Complex UI Layouts** — It relies on standard Markdown mapping; custom CSS/animations are out of scope.
- **Security Logic** — It is a logic definition layer; auth and validation must be handled at the engine level.
- **Multi-file structures** — The protocol enforces a "single-file-app" philosophy for simplicity.

---

## 3. DATA CONTRACTS

The protocol defines state and actions using specific syntax parsable by the engine.

```typescript
// === Protocol State Schema ===

export interface AppNode {
  id: string;      // Derived from H2 text
  content: string; // Markdown content (text, bullets, tables)
  actions: Action[]; 
}

export interface Action {
  text: string;    // Button/Link text
  type: "goto" | "call" | "hybrid";
  target: string;  // node_id or function_name
}

export interface AppState {
  appName: string; // From H1
  nodes: AppNode[];
  variables: Record<string, any>; // Tracked via {var_name}
}
```

**Mapping Rules:**
* **Declaration:** `{variable_name}` inside text.
* **Navigation:** `[Text](goto:node_id)`
* **Call:** `[Text](call:function_name)`
* **Hybrid:** `[Text](call:fn;goto:node)`

---

## 4. OBJECTIVE FUNCTION

The CI decides if a generated `program.md` is valid using structural and syntax gates.

### Hard Gates
- **Hierarchy Gate:** Must have exactly one H1 and at least one H2.
- **Syntax Gate:** All `call:` and `goto:` links must follow standard regex `\((call|goto):[a-z0-0_]+\)`.
- **Variable Gate:** All `{}` variables must be declared in an initialization block or used in a `call`.

### Scalar Metric
The metric is the **Deterministic Execution Score (DES)**:
`DES = (valid_actions / total_actions) * 100`

Merge Rule: `Hard Gates == Pass` AND `DES(PR) >= DES(main)`.

---

## 5. RATCHET RULE

This spec's PR merges if: all hard gates pass AND DES(PR) ≥ DES(main).

---

> [!NOTE]
> This protocol ensures that any app idea captured by Nokta can be turned into a "living" Markdown file that acts as the source of truth for the final mobile UI.
