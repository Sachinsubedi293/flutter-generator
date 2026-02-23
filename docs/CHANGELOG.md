# Changelog

All notable changes to the Flutter Clean Architecture Generator.

---

## [3.0.0] — 2026-02-23

### 🆕 Added

#### Multi-class & JSON Schema Support

- **Multi-class Dart parsing** — brace-matching parser handles `Welcome + Member` schemas; the root class becomes the main entity and dependent classes get their own entity + model files automatically
- **JSON input** — paste a raw JSON object (or array) directly into the code parser; the parser detects it by the leading `{` / `[` and converts all value types to Dart types (`str→String`, `int→int`, `float→double`, `bool→bool`, `null→dynamic?`, nested object → sub-class, `[{…}]→List<ClassName>`)
- **JSON example button** — loads a ready-made nested JSON sample with `author` and `members` sub-objects

#### Sub-class Management

- **Sub-class panel** in Entity & Fields tab showing each detected sub-class with fields in an expandable Treeview
- **➕ Add Sub-Class** — full modal dialog: PascalCase name, inline field table (add/edit/remove rows), option to automatically add the new class as a field in the main entity (as plain type or `List<>`)
- **✏️ Edit Sub-Class** — reopen the dialog pre-filled with existing fields
- **🗑️ Remove Sub-Class** — with confirmation
- `_refresh_type_combo()` — sub-class names (and `List<ClassName>`) are kept in sync in the Add Field type combo automatically

#### Fields Table

- **Entity Fields panel** upgraded from a plain `Listbox` to a `Treeview` table with **Type / Field Name / Nullable?** columns
- Nullable rows visually dimmed; ✓ / – symbols in the Null? column
- `edit_selected_field` dialog type-combo now includes all current sub-class types

#### Unit Test Generation

- New `generators/test_generator.py` — `TestGenerator` class
- Generates 5 real Dart test files per feature when _Generate Unit Tests_ is checked:
  - `{f}_entity_test.dart` — entity construction + `copyWith`
  - `{f}_model_test.dart` — `fromJson`, `toJson`, `toEntity`, `fromEntity`
  - `{f}_repository_impl_test.dart` — Mocktail mock, success + error stubs
  - `get_{f}_usecase_test.dart` — Mocktail mock repository, get-data stub
  - `{f}_fixture.dart` — shared JSON / Model / Entity fixtures in `test/helpers/`
- Sample values derived from field types automatically

#### Preview Tree

- **Preview tab** completely rebuilt — file tree on the left, generated code on the right
- Click any `.dart` node to see its generated source in real time
- Tree now includes **test files** (when enabled) and **core library files** (pagination, Dio, common models/widgets) — all clickable

#### UI / UX

- **Wizard navigation** — Back ◀ / Next ▶ / ✨ Generate Files buttons at the bottom; Generate is only visible on the last tab; step label shows "Step 1 of 4 — …"
- **Scrollable Entity tab left panel** — Canvas + Scrollbar wrapper; never cuts off the sub-class panel at small window sizes; mousewheel bound on Enter / unbound on Leave
- **Structure text independent scroll** — in the Options tab, the ScrolledText widget captures its own `<MouseWheel>` event, preventing the outer canvas from stealing it

### 🛠️ Changed

- `update_fields_listbox()` renamed internally; now rebuilds the Treeview table
- `create_preview_tab()` fully rewritten — removed combobox selector approach
- `update_preview()` populates the file tree instead of showing one file at a time
- `generate_structure()` — replaced `# TODO: Generate test files` with real `TestGenerator` calls
- `update_sub_classes_tree()` uses `iid=cls_name` for direct selection-based editing

### 🐛 Fixed

- Left panel sub-class Treeview cut off at small window sizes (Canvas scroll wrapper fix)
- Options tab structure text stealing focus from outer canvas scroll (mousewheel rebind fix)
- `List<Member>` fields in `toJson` incorrectly emitting nullable `?.` on required fields
- Duplicate generator methods left over after rewrite causing import-time errors

---

## [2.0.0] — 2025-11-30

### 🎉 Initial Release

- Modern tabbed GUI (4 tabs)
- Entity, Model, Repository, UseCase, Provider, DataSource generation
- Freezed, Dartz, Riverpod, Retrofit, Hive integration
- Quick Templates (Auth, Product, Blog, Order)
- Save / Load JSON configs
- File structure preview
- Live code preview
- Windows + Unix launcher scripts
- Pagination support (offset / cursor)
- Dio configuration generator
- Common models + widgets generator

---

## Roadmap

- [ ] Dark mode theme
- [ ] Recent projects list
- [ ] Custom code templates / overrides
- [ ] Bloc / Cubit provider variant
- [ ] Export generated files as `.zip`
- [ ] Validate generated Dart syntax before writing
