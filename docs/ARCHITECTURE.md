# 🏗️ Generator Architecture

## High-Level Workflow

```
┌───────────────────────────────────────────────────────────────────┐
│               FLUTTER CLEAN ARCH GENERATOR  v3.0                  │
└───────────────────────────────────────────────────────────────────┘
              │
    ┌─────────┴──────────┐
    ▼                    ▼
┌──────────────┐   ┌───────────────┐
│  USER INPUT  │   │  JSON / CODE  │
│              │   │    PARSER     │
│ • Path       │   │               │
│ • Feature    │   │ • Dart class  │
│ • Fields     │   │ • Multi-class │
│ • Sub-classes│   │ • Raw JSON    │
│ • Options    │   │               │
└──────┬───────┘   └───────┬───────┘
       └──────────┬─────────┘
                  ▼
       ┌────────────────────┐
       │   FIELD PROCESSOR  │
       │                    │
       │ • Primary class    │
       │ • Sub-classes dict │
       │ • Type mapping     │
       │ • Null-safety      │
       └──────────┬─────────┘
                  │
     ┌────────────┼────────────────────────┐
     ▼            ▼                        ▼
┌─────────┐  ┌─────────┐            ┌───────────┐
│ ENTITY  │  │  MODEL  │            │   TEST    │
│  GEN    │  │   GEN   │            │   GEN     │
│         │  │         │            │           │
│ Freezed │  │fromJson │            │ entity_t  │
│ Plain   │  │toJson   │            │ model_t   │
│ imports │  │toEntity │            │ repo_t    │
│ sub-cls │  │fromEntity           │ usecase_t │
└────┬────┘  └────┬────┘            │ fixture   │
     │            │                 └─────┬─────┘
     └────────────┴──────────┐            │
                    ▼         │            │
           ┌────────────┐     │            │
           │ REPOSITORY │     │            │
           │    GEN     │     │            │
           │ interface  │     │            │
           │ impl       │     │            │
           └─────┬──────┘     │            │
                 │            │ FILE       │
     ┌───────────┤            │ WRITER     │
     ▼           ▼            │            │
 ┌──────────┐ ┌──────────┐   │            │
 │ USECASE  │ │DATASOURCE│   │            │
 │   GEN    │ │   GEN    │   │            │
 │          │ │ remote   │   │            │
 │ dartz    │ │ local    │   │            │
 └────┬─────┘ └────┬─────┘   │            │
      │             │         │            │
      └──────┬──────┘         │            │
             ▼                │            │
      ┌─────────────┐         │            │
      │  PROVIDER   │         │            │
      │    GEN      │         │            │
      │ riverpod    │         │            │
      │ pagination  │         │            │
      └──────┬──────┘         │            │
             │                │            │
             └────────────────┘            │
                      ▼                    ▼
           ┌────────────────────────────────────┐
           │             FILE WRITER            │
           │                                    │
           │  lib/features/{feature}/           │
           │  test/features/{feature}/          │
           │  test/helpers/                     │
           │  lib/core/  (optional)             │
           └────────────────────────────────────┘
```

---

## Module Map

```
flutter_clean_arch_generator.py        ← Main GUI application
│
├── generators/
│   ├── entity_generator.py            ← Domain entity (Freezed / plain)
│   ├── model_generator.py             ← Data model with JSON serialization
│   ├── repository_generator.py        ← Repository interface + impl
│   ├── usecase_generator.py           ← UseCase (dartz Either or plain)
│   ├── provider_generator.py          ← Riverpod providers
│   ├── datasource_generator.py        ← Remote + local data sources
│   ├── test_generator.py              ← Unit test stubs (NEW v3.0)
│   ├── pagination_generator.py        ← PaginatedResponse, state, mixin, widget
│   ├── dio_generator.py               ← Dio + interceptor config
│   ├── common_models_generator.py     ← Shared core models
│   └── common_widgets_generator.py    ← Shared core widgets
│
├── utils/
│   ├── file_utils.py                  ← File I/O, code parser, structure preview
│   └── config_manager.py             ← JSON config load/save, last-path memory
│
└── ui/
    └── modern_theme.py                ← ttk style definitions
```

---

## Parser Logic (`utils/file_utils.py`)

### Dart Code Path

```
input text
  │
  ├─ extract_all_classes_from_code()   brace-matching multi-class parser
  │     returns Dict[class_name → fields]
  │
  ├─ get_primary_and_sub_classes()     root = class not referenced by others
  │     returns (primary_name, {sub_name: fields})
  │
  └─ _extract_fields_from_class_body() parses final Type? name; / required this.x
```

### JSON Path (NEW v3.0)

```
input text starts with { or [
  │
  └─ _parse_from_json()
        │
        ├─ json.loads()
        ├─ _json_dict_to_fields()      str→String, int→int, float→double …
        └─ _json_val_to_dart_type()    dict→ClassName (added to sub_classes)
                                       list of dict → List<ClassName>
```

---

## Sub-class Flow

```
self.sub_classes: Dict[str, List[Tuple]]
        │
        ├── auto-populated by parse_entity_code()  (from Dart or JSON)
        ├── manually managed via add/edit/remove sub-class dialog
        │
        ├── EntityGenerator(sub_class_names=[...])
        │     → imports 'sub.dart' for List<Sub> fields
        │
        ├── ModelGenerator(sub_class_names=[...])
        │     → SubModel.fromJson() / .toJson() in serialization
        │     → imports 'sub_model.dart'
        │
        └── generate_structure() loops over sub_classes
              → writes domain/entities/{sub}.dart
              → writes data/models/{sub}_model.dart
```

---

## Preview Tree Architecture

```
create_preview_tab()
  ├── Left pane: preview_file_tree  (ttk.Treeview, show="tree")
  │     nodes → iid → _preview_node_map[iid] = lambda: <generated code>
  │     click → _on_preview_tree_select() → calls lambda → shows in right pane
  │
  └── Right pane: preview_text  (ScrolledText, Consolas)
```

Tree is rebuilt by `update_preview()` which is called automatically when the user navigates to the Preview tab.

---

## Test Generator (`generators/test_generator.py`)

```
TestGenerator(feature_name, fields, sub_class_names)
  │
  ├── generate_entity_test()         → domain/{f}_entity_test.dart
  ├── generate_model_test()          → data/{f}_model_test.dart
  ├── generate_repository_test()     → data/{f}_repository_impl_test.dart
  ├── generate_usecase_test()        → domain/get_{f}_usecase_test.dart
  └── generate_fixture()             → helpers/{f}_fixture.dart

Sample-value helpers:
  _sample_dart_value(type, nullable) → minimal valid Dart literal
  _sample_json_value(type, nullable) → minimal JSON-compatible literal
```
