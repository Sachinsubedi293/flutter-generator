# 📚 Complete Guide

> Flutter Clean Architecture Generator v3.0 — Comprehensive Reference

---

## Table of Contents

1. [Overview](#1-overview)
2. [UI Layout](#2-ui-layout)
3. [Schema Parsing](#3-schema-parsing)
4. [Sub-class Management](#4-sub-class-management)
5. [Options Reference](#5-options-reference)
6. [Code Generation Deep-Dive](#6-code-generation-deep-dive)
7. [Unit Test Generation](#7-unit-test-generation)
8. [Preview Tree](#8-preview-tree)
9. [Configuration Files](#9-configuration-files)
10. [Advanced Patterns](#10-advanced-patterns)

---

## 1. Overview

The generator takes a feature definition (name + fields + options) and produces a complete **Clean Architecture** Flutter module with zero boilerplate. It runs as a standalone Python desktop app — no VS Code extension or CLI required.

### Clean Architecture layers produced

```
Presentation  →  Providers (Riverpod)
Domain        →  Entity, Repository interface, UseCase
Data          →  Model (DTO), Repository impl, DataSources
```

---

## 2. UI Layout

The app has **four tabs** navigated with **Back ◀ / Next ▶** buttons at the bottom. The **✨ Generate Files** button appears only on the last tab.

### Tab 1 — Basic Setup

- **Flutter Project Path** — root of your project; click Browse or Auto-detect
- **Feature Name** — `snake_case`; this becomes the directory name and all file prefixes
- **Quick Templates** — Auth, Product, Blog, Order; prefills feature name + fields

### Tab 2 — Entity & Fields

**Left panel (scrollable)**

```
┌─ Entity Fields ─────────────────────────────┐
│  Type        │ Field Name   │ Null?          │
│  String      │ id           │ –              │
│  List<Member>│ members      │ –              │
│  int?        │ count        │ ✓              │
├─────────────────────────────────────────────│
│  [Add New Field form]                        │
│  Type: ▼   Name: ___   □ Nullable           │
│  [➕ Add]  [✏️ Edit]  [🗑️ Remove]  [🔄 Clear]│
└─────────────────────────────────────────────┘

┌─ Detected Sub-Classes ──────────────────────┐
│  Member → member.dart / member_model.dart    │
│    ├ id     String   –                       │
│    └ name   String   –                       │
│  [➕ Add Sub-Class] [✏️ Edit] [🗑️ Remove]     │
└─────────────────────────────────────────────┘
```

**Right panel** — code input with Parse / Load Example / JSON Example buttons and a status label.

### Tab 3 — Options

Package toggles, generation options, file structure preview text.

### Tab 4 — Preview

Left: file tree (all files including core + tests).  
Right: generated code for selected file.

---

## 3. Schema Parsing

### Dart Input

Paste one or more Dart class definitions. The parser uses brace-matching (not regex) to handle multi-class files.

**Supported field patterns:**

```dart
final String name;
final String? email;
required this.id,
String get displayName => ...   // skipped (getter)
```

**Multi-class detection:**  
The parser finds all class names, then determines the _primary_ class as the one not referenced in any other class's fields. Sub-classes go to the sub-class panel.

### JSON Input

Paste a raw JSON object or array. The parser:

- Detects the leading `{` or `[` and routes accordingly
- Maps JSON types → Dart types:

| JSON               | Dart                                       |
| ------------------ | ------------------------------------------ |
| `string`           | `String`                                   |
| `integer`          | `int`                                      |
| `float`            | `double`                                   |
| `boolean`          | `bool`                                     |
| `null`             | `dynamic` (nullable)                       |
| `"2024-01-01T..."` | `String` (use DateTime manually if needed) |
| nested `{}`        | `ClassName` (added to sub-classes)         |
| `[{}]`             | `List<ClassName>`                          |
| `[]`               | `List<dynamic>`                            |

Class names for nested objects are derived from the JSON key (first letter uppercased).  
For array items, the singular form of the key is used (e.g. `members` → `Member`).

---

## 4. Sub-class Management

### What are sub-classes?

A sub-class is a dependent data type referenced in one of the main entity's fields — e.g. `List<Member>` or `Address`. The generator creates:

- `domain/entities/{sub}.dart`
- `data/models/{sub}_model.dart`

And the main entity's model gets correct `fromJson` / `toJson` handling:

```dart
// fromJson for List<Member>
members: (json['members'] as List<dynamic>)
    .map((e) => MemberModel.fromJson(e as Map<String, dynamic>))
    .toList(),

// toJson
'members': members.map((e) => (e as MemberModel).toJson()).toList(),
```

### Adding manually

Click **➕ Add Sub-Class**. The dialog has:

1. **Class Name** — must be PascalCase
2. **Fields table** — same Type / Name / Nullable? columns; inline add/edit/remove
3. **"Also add as field"** — inserts `ClassName` or `List<ClassName>` into the main entity automatically
4. **Save** validates: non-empty name, starts uppercase, at least one field

### Editing

Select the class-name row in the sub-classes panel (not a field row), click **✏️ Edit Sub-Class**. The dialog opens pre-filled.

### Effect on type combo

After any sub-class operation, `_refresh_type_combo()` runs and adds `ClassName` and `List<ClassName>` to the Add Field type dropdown.

---

## 5. Options Reference

### Package Dependencies

| Option       | What it adds                                                                |
| ------------ | --------------------------------------------------------------------------- |
| **Freezed**  | `@freezed` annotation, `part '…freezed.dart'`, `copyWith`, pattern matching |
| **Dartz**    | `Either<Failure, Result>` return types in repository + usecase              |
| **Riverpod** | `StateNotifierProvider` + `StateNotifier` in providers file                 |
| **Retrofit** | `@RestApi()` + `@GET()/@POST()` annotations in remote data source           |
| **Hive**     | `@HiveType()` + `HiveField` annotations in model; Hive-based local source   |

### Generation Options

| Option                  | Files created                                    |
| ----------------------- | ------------------------------------------------ |
| **Generate Unit Tests** | 5 `.dart` test files + 1 fixture helper (see §7) |

### Common / Core Options

| Option             | Location                                 | Files                                                                                                                                                  |
| ------------------ | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Dio Config**     | `lib/core/network/`                      | `dio_provider.dart`, `auth_interceptor.dart`, `error_interceptor.dart`, `retry_interceptor.dart`, `cache_interceptor.dart`, `logging_interceptor.dart` |
| **Common Models**  | `lib/core/models/`                       | Shared domain models                                                                                                                                   |
| **Common Widgets** | `lib/core/widgets/`                      | Shared UI widgets                                                                                                                                      |
| **Pagination**     | `lib/core/models/` + `lib/core/widgets/` | `paginated_response.dart`, `paginated_state.dart`, `pagination_mixin.dart`, `paginated_list_view.dart`                                                 |

Pagination type: **offset** (page number + limit) or **cursor** (next-page token).

### Requires Auth

When checked, the providers file references an authenticated Dio provider instead of the plain one.

---

## 6. Code Generation Deep-Dive

### Entity Generator

| Setting     | Freezed output             | Plain output               |
| ----------- | -------------------------- | -------------------------- |
| Fields      | `const factory` params     | constructor + final fields |
| Nullable    | `String?`                  | `String?`                  |
| Sub-classes | `import 'sub.dart'` at top | same                       |
| Equality    | via `@freezed`             | manual `==` / `hashCode`   |

### Model Generator

The model extends the entity and adds JSON I/O:

```dart
// Freezed variant
@freezed
class UserProfileModel with _$UserProfileModel implements UserProfile {
  factory UserProfileModel.fromJson(Map<String, dynamic> json) => ...
}

// Plain variant
class UserProfileModel extends UserProfile {
  factory UserProfileModel.fromJson(Map<String, dynamic> json) => ...
  Map<String, dynamic> toJson() => { ... }
  UserProfile toEntity() => ...
  static UserProfileModel fromEntity(UserProfile e) => ...
}
```

**`List<SubClass>` handling:**

```dart
// fromJson
list: (json['list'] as List<dynamic>)
    .map((e) => SubModel.fromJson(e as Map<String, dynamic>))
    .toList(),

// toJson (required field — no ?.)
'list': list.map((e) => (e as SubModel).toJson()).toList(),

// toJson (nullable field)
'list': list?.map((e) => (e as SubModel).toJson()).toList(),
```

### Repository Generator

Interface:

```dart
abstract class UserProfileRepository {
  Future<Either<Failure, UserProfile>> getUserProfile();
}
```

Implementation:

```dart
class UserProfileRepositoryImpl implements UserProfileRepository {
  final UserProfileRemoteDataSource remoteDataSource;
  final UserProfileLocalDataSource  localDataSource;
  ...
}
```

### UseCase Generator

```dart
class GetUserProfile {
  final UserProfileRepository repository;
  GetUserProfile(this.repository);

  Future<Either<Failure, UserProfile>> call(NoParams params) =>
      repository.getUserProfile();
}
```

### Provider Generator (Riverpod)

```dart
final userProfileProvider =
    StateNotifierProvider<UserProfileNotifier, UserProfileState>((ref) {
  final repo = ref.read(userProfileRepositoryProvider);
  return UserProfileNotifier(repo);
});
```

With pagination, a `PaginationMixin` is added and state extends `PaginatedState<UserProfile>`.

---

## 7. Unit Test Generation

When **🧪 Generate Unit Tests** is checked, `TestGenerator` produces five files.

### Sample values

The generator picks safe defaults for each Dart type:

| Type         | Sample value           |
| ------------ | ---------------------- |
| `String`     | `'test_value'`         |
| `int`        | `0`                    |
| `double`     | `0.0`                  |
| `bool`       | `false`                |
| `DateTime`   | `DateTime(2024, 1, 1)` |
| `List<T>`    | `const []`             |
| `Map<K,V>`   | `const {}`             |
| nullable     | `null`                 |
| custom class | `ClassName()`          |

### Entity test pattern

```dart
group('UserProfile entity', () {
  test('should create a valid UserProfile', () { ... });
  test('copyWith should return entity with updated name', () { ... });
});
```

### Model test pattern

```dart
group('UserProfileModel', () {
  test('fromJson should return a valid model', () { ... });
  test('toJson should return the correct map',  () { ... });
  test('toEntity should return a valid UserProfile', () { ... });
  test('fromEntity should return a valid UserProfileModel', () { ... });
});
```

### Repository test pattern

Uses [mocktail](https://pub.dev/packages/mocktail):

```dart
class MockUserProfileRemoteDataSource extends Mock
    implements UserProfileRemoteDataSource {}
```

Includes success + error test stubs with TODO comments to fill in.

### Fixture helper

```dart
const tUserProfileJson = <String, dynamic>{ 'id': 'test_value', ... };
final tUserProfileModel = UserProfileModel(...);
final tUserProfile = tUserProfileModel.toEntity();
```

> **Important:** Replace `your_app` in import paths with your actual package name.

---

## 8. Preview Tree

The Preview tab is a split-pane view:

```
┌─ Files to generate ──────┬─ Generated Code ───────────────────────┐
│ 📁 lib/features/user_… │ // Click ← any .dart file to preview  │
│   📁 data/              │                                         │
│     📁 datasources/     │ import 'package:flutter_test/…         │
│       📄 …_remote…dart  │                                         │
│     📁 models/          │ void main() {                           │
│       📄 user_profile…  │   group('UserProfile entity', () {     │
│       📄 address_mod…   │     ...                                 │
│   📁 domain/            │   });                                   │
│     📄 user_profile…    │ }                                       │
│ 📁 test/features/…      │                                         │
│   📁 data/              │                                         │
│     📄 …model_test…     │                                         │
│ 📁 test/helpers/        │                                         │
│   📄 …fixture.dart      │                                         │
│ 📁 lib/core/            │                                         │
│   📁 network/           │                                         │
│     📄 dio_provider…    │                                         │
└──────────────────────────┴─────────────────────────────────────────┘
```

- Folder nodes do nothing when clicked
- File nodes call the generator lambda and display the source
- The tree is rebuilt each time you navigate to the Preview tab

---

## 9. Configuration Files

### Saving a config

Bottom bar → **Save Config** → choose a `.json` file.

Saved fields include:

```json
{
  "feature_name": "user_profile",
  "base_path": "/path/to/flutter/project",
  "use_freezed": true,
  "use_dartz": true,
  "use_riverpod": true,
  "use_retrofit": false,
  "use_hive": true,
  "generate_tests": true,
  "fields": [
    ["String", "id", false],
    ["String", "name", false]
  ],
  "sub_classes": {
    "Address": [
      ["String", "street", false],
      ["String", "city", false]
    ]
  }
}
```

### Loading

Bottom bar → **Load Config** → select file → all fields, options, and sub-classes restored.

---

## 10. Advanced Patterns

### Nested list of objects

Paste JSON:

```json
{ "items": [{ "sku": "ABC", "qty": 1 }] }
```

Result: `List<Item>` field in main entity; `Item` sub-class generated automatically.

### Pagination

Enable **Pagination** in Options. Choose **offset** or **cursor**. The providers file gets a `PaginatedState<Feature>` notifier and the data source gets paginated method signatures.

### Authenticated API

Enable **Requires Auth** in Options. The providers file references `authenticatedDioProvider` from `lib/core/network/auth_interceptor.dart`.

### Custom types

In the Add Field type combo, type any custom type (e.g. `Color`, `LatLng`). The entity will use that type; the model will treat it as a plain assignment in `fromJson` (you may need to add a custom converter).

### Multiple features from one schema

Use **Save Config** after configuring the primary feature, then repeat for each sub-feature by loading the config and adjusting the feature name and fields.
