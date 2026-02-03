# AGENTS.md

## Repository overview
- Monorepo managed by Turborepo + pnpm.
- Apps: `apps/web` (Next.js), `apps/mobile` (Expo), `apps/docs` (Astro), `apps/api` (FastAPI).
- Packages: `packages/ui`, `packages/supabase`, `packages/graphql`, `packages/config`.
- No Cursor rules found in `.cursor/rules/` or `.cursorrules`.
- No Copilot rules found in `.github/copilot-instructions.md`.

## Directory layout
- `apps/web`: Web app (Next.js, App Router, `src/` layout).
- `apps/mobile`: Mobile app (Expo, React Native).
- `apps/docs`: Docs site (Astro, Mintlify-like UI).
- `apps/api`: FastAPI service (SQLModel + AI services).
- `packages/ui`: Shared UI primitives.
- `packages/graphql`: Apollo client setup and shared GraphQL utilities.
- `packages/supabase`: Supabase client factory and helpers.
- `packages/config`: Shared tooling configs (Biome, TS base).

## Build, lint, test commands
Run commands from the repo root unless noted.

### Root (Turborepo)
- Dev (all): `pnpm dev`
- Build (all): `pnpm build`
- Lint (all): `pnpm lint`
- Typecheck (all): `pnpm typecheck`
- Format (all): `pnpm format`

### Web (Next.js)
- Dev: `pnpm --filter @smart-finance/web dev`
- Build: `pnpm --filter @smart-finance/web build`
- Start: `pnpm --filter @smart-finance/web start`
- Lint: `pnpm --filter @smart-finance/web lint`
- Typecheck: `pnpm --filter @smart-finance/web typecheck`

### Mobile (Expo)
- Dev: `pnpm --filter @smart-finance/mobile start`
- Android: `pnpm --filter @smart-finance/mobile android`
- iOS: `pnpm --filter @smart-finance/mobile ios`
- Web: `pnpm --filter @smart-finance/mobile web`
- Lint: `pnpm --filter @smart-finance/mobile lint`
- Typecheck: `pnpm --filter @smart-finance/mobile typecheck`

### Docs (Astro)
- Dev: `pnpm --filter @smart-finance/docs dev`
- Build: `pnpm --filter @smart-finance/docs build`
- Preview: `pnpm --filter @smart-finance/docs preview`
- Lint: `pnpm --filter @smart-finance/docs lint`

### API (FastAPI)
- Install deps: `python3 -m pip install -r apps/api/requirements.txt`
- Run dev server: `python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
  - Run from `apps/api`.
  - Requires `DATABASE_URL` (Supabase Postgres).

### Single-test commands (not wired yet)
- JS/TS unit tests: TBD (choose Vitest/Jest and update).
- Mobile tests: TBD (choose Jest/Detox and update).
- API tests: `pytest path/to/test_file.py::test_name` (when pytest added).

### Scripts and tooling notes
- Use `pnpm --filter <package>` to run a script in a single workspace.
- Use Turbo for cross-package tasks; do not run `npm` or `yarn` here.
- Keep `package.json` scripts aligned with Turbo pipeline names.

## Code style and conventions

### General
- Keep changes focused; avoid formatting unrelated files.
- Prefer clear naming over brevity.
- No secrets in git; use `.env` files locally.
- Prefer small, composable modules over monolithic files.
- Add comments only when behavior is non-obvious.

### TypeScript / React
- Formatter + linter: Biome (`biome.json`).
- Imports order: standard, third-party, internal; remove unused imports.
- Prefer type inference inside modules; add explicit types at public boundaries.
- Components: `PascalCase`, hooks: `useX`, variables: `camelCase`.
- Keep UI components in `packages/ui` for reuse across web/mobile.
- Avoid `any`; use narrow types and helper type guards when needed.
- Use `const` by default and prefer immutable data flow.

### Next.js (web)
- Use the app router in `apps/web/src/app`.
- Keep styling in `apps/web/app/globals.css` or component-scoped styles.
- Use `@smart-finance/graphql` for Apollo client setup.
- Prefer server components where possible; use client components only when needed.
- Keep layout and route segments small and composable.

### Expo (mobile)
- Keep entry in `apps/mobile/App.tsx`.
- Prefer shared UI primitives from `packages/ui`.
- Avoid platform-specific branching unless necessary; isolate it when needed.
- Use `StyleSheet.create` for styles; avoid inline style objects in render.

### GraphQL (packages/graphql)
- Apollo client factory lives in `packages/graphql/src/client.ts`.
- Keep schema/client utilities in this package for reuse.
- Keep fragments and queries colocated with the feature folder when added.

### Supabase (packages/supabase)
- Use `createSupabaseClient` factory; pass env values from app configs.
- Do not hardcode keys; read from environment.
- Prefer typed helpers for table access once schema types exist.

### FastAPI / SQLModel (apps/api)
- Keep models in `apps/api/app/models.py`.
- Routers go in `apps/api/app/routers`.
- Keep AI logic under `apps/api/app/services/ai`.
- Import order: stdlib, third-party, local.
- Use async endpoints; return typed dicts or Pydantic models.
- Prefer explicit response models for public API routes.
- Add request validation early and return consistent error shapes.

### Error handling
- Add context to errors (operation, key inputs).
- Avoid silent failures; log or propagate.
- In API routes, return structured error responses.
- Do not expose secrets or raw stack traces to clients.

### Naming conventions
- Files and folders: `kebab-case` where typical, otherwise follow framework norms.
- Booleans: prefix with `is`, `has`, `can`.
- Avoid abbreviations unless universally known.

### Dependencies
- Add dependencies only when needed; remove unused ones.
- Keep shared utilities in `packages/*` when used by multiple apps.

## Formatting and linting
- JS/TS uses Biome. Run `pnpm format` for repo-wide formatting.
- Python lint/format is not configured yet (add ruff/black later).

## Commit rules
- Husky + commitlint configured in root.
- Use Conventional Commits (e.g., `feat(api): add transaction model`).

## Documentation
- Docs live in `apps/docs` with a Mintlify-like style.
- Add new docs in `apps/docs/src/pages`.
- Keep titles short and use clear sections.
- Any new feature or endpoint must be documented clearly in the docs.

## Bruno collections
- Bruno collection lives in `Bruno - Smart Finance`.
- Environments: `SmartFinance - Local` and `SmartFinance - Prod`.
- Update `API_URL` and Supabase variables per environment.

## Environment variables
- `DATABASE_URL` for FastAPI (Supabase Postgres).
- App-specific keys should be loaded via env and not committed.
