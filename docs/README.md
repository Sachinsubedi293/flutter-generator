# Flutter Clean Architecture Generator

A modern Python/tkinter GUI that scaffolds a complete **Flutter Clean Architecture** feature from a single form — no more writing the same boilerplate for every new feature.

---

## ✨ Features

### Schema / Input

| Feature                      | Details                                                                                |
| ---------------------------- | -------------------------------------------------------------------------------------- |
| **Multi-class Dart parsing** | Paste a schema with `Welcome + Member` classes; each gets its own entity + model files |
| **JSON parsing**             | Paste raw JSON — nested objects auto-become sub-classes                                |
| **Manual field table**       | Type / Field Name / Nullable? table with Add, Edit (double-click), Remove              |
| **Sub-class panel**          | Add / Edit / Remove dependent sub-classes manually via a full field editor dialog      |

### Code Generation

| File                                | Description                                                    |
| ----------------------------------- | -------------------------------------------------------------- |
| `{feature}.dart`                    | Domain entity (Freezed or plain)                               |
| `{feature}_model.dart`              | Data model with `fromJson`, `toJson`, `toEntity`, `fromEntity` |
| `{feature}_repository.dart`         | Repository interface                                           |
| `{feature}_repository_impl.dart`    | Repository implementation                                      |
| `get_{feature}.dart`                | UseCase                                                        |
| `{feature}_remote_data_source.dart` | Remote data source (Retrofit or manual)                        |
| `{feature}_local_data_source.dart`  | Local data source (Hive or manual)                             |
| `{feature}_providers.dart`          | Riverpod providers                                             |
| Sub-class entity + model            | Separate files per dependent class                             |

### Test Generation (optional)

| File                                  | What it tests                                  |
| ------------------------------------- | ---------------------------------------------- |
| `{feature}_entity_test.dart`          | Entity construction + `copyWith`               |
| `{feature}_model_test.dart`           | `fromJson`, `toJson`, `toEntity`, `fromEntity` |
| `{feature}_repository_impl_test.dart` | Repository with Mocktail mocks                 |
| `get_{feature}_usecase_test.dart`     | UseCase with Mocktail mock repository          |
| `{feature}_fixture.dart`              | Shared JSON map + Model + Entity fixtures      |

### Core / Shared (optional)

- **Pagination** — `PaginatedResponse`, `PaginationState`, `PaginationMixin`, `PaginatedListView`
- **Dio configuration** — `DioProvider`, `AuthInterceptor`, `ErrorInterceptor`, `RetryInterceptor`, `CacheInterceptor`, `LoggingInterceptor`
- **Common models** — shared domain models in `lib/core/models/`
- **Common widgets** — shared UI widgets in `lib/core/widgets/`

### UI & UX

- Wizard navigation with **Back / Next / Generate** (Generate only visible on the last tab)
- **Preview tree** — click any `.dart` node to see its generated source; includes test & core files
- Scrollable left panel in Entity tab
- Structure preview text has its own independent mousewheel scroll
- Save / load feature configs as JSON

---

## 📁 Generated Directory Structure

```
lib/
└── features/
    └── {feature}/
        ├── data/
        │   ├── datasources/
        │   │   ├── {feature}_remote_data_source.dart
        │   │   └── {feature}_local_data_source.dart
        │   ├── models/
        │   │   ├── {feature}_model.dart
        │   │   └── {sub_class}_model.dart   ← per sub-class
        │   └── repositories/
        │       └── {feature}_repository_impl.dart
        └── domain/
            ├── entities/
            │   ├── {feature}.dart
            │   └── {sub_class}.dart          ← per sub-class
            ├── repositories/
            │   └── {feature}_repository.dart
            └── usecases/
                └── get_{feature}.dart

# With tests:
test/
├── features/
│   └── {feature}/
│       ├── data/
│       │   ├── {feature}_model_test.dart
│       │   └── {feature}_repository_impl_test.dart
│       └── domain/
│           ├── {feature}_entity_test.dart
│           └── get_{feature}_usecase_test.dart
└── helpers/
    └── {feature}_fixture.dart

# With core options:
lib/core/
├── network/      ← Dio + interceptors
├── models/       ← common models + pagination
└── widgets/      ← common widgets
```

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run
python flutter_clean_arch_generator.py
# or on Windows:
run_generator.bat
# or on Unix:
./run_generator.sh
```

See [docs/QUICK_START_CARD.md](QUICK_START_CARD.md) for the visual 5-step guide.

---

## 📦 Requirements

- Python ≥ 3.8
- `pyyaml` (listed in `requirements.txt`)
- `tkinter` (bundled with standard Python)

---

## 📚 Documentation

Full documentation is in the [`docs/`](.) folder — start with [INDEX.md](INDEX.md).
