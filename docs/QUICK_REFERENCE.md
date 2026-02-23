# 🔖 Quick Reference

> Flutter Clean Architecture Generator v3.0

---

## Commands

```bash
# Run
python flutter_clean_arch_generator.py

# Install deps
pip install -r requirements.txt

# After generation
flutter pub get
flutter pub run build_runner build --delete-conflicting-outputs
```

---

## Tab Summary

| Tab                | Key actions                                                            |
| ------------------ | ---------------------------------------------------------------------- |
| 📁 Basic Setup     | Set project path, feature name, quick templates                        |
| 🏗️ Entity & Fields | Add fields manually, parse Dart code, parse JSON, manage sub-classes   |
| ⚙️ Options         | Toggle packages, enable tests, structure preview                       |
| 👁️ Preview         | Click a file in the tree to preview its generated code; click Generate |

Bottom bar: **◀ Back** / **Next ▶** / **✨ Generate Files** (last tab only)

---

## Entity & Fields Panel

### Field table columns

`Type` | `Field Name` | `Null?` (✓ / –)

Double-click a row or select + click **✏️ Edit** to edit.

### Parse inputs

| Input                           | How to trigger                                        |
| ------------------------------- | ----------------------------------------------------- |
| Dart class / multi-class schema | Paste → 🔍 Parse Fields                               |
| Raw JSON object / array         | Paste → 🔍 Parse Fields (auto-detected by `{` or `[`) |
| Example JSON                    | Click **{ } JSON Example**                            |
| Example Dart                    | Click **📋 Load Example**                             |

### Sub-class buttons

| Button              | Action                                           |
| ------------------- | ------------------------------------------------ |
| ➕ Add Sub-Class    | Opens editor dialog; optionally inserts as field |
| ✏️ Edit Sub-Class   | Select class-name row first                      |
| 🗑️ Remove Sub-Class | Select class-name row first                      |

---

## Type Dropdown Values

```
String          int             double          bool
DateTime        List<String>    List<int>
Map<String, dynamic>
{SubClassName}  List<{SubClassName}>            Custom
```

Sub-class types appear automatically after parsing or adding a sub-class.

---

## Generated Files Reference

```
lib/features/{f}/
  data/
    datasources/  {f}_remote_data_source.dart
                  {f}_local_data_source.dart      (Hive only)
    models/       {f}_model.dart
                  {sub}_model.dart                (per sub-class)
    repositories/ {f}_repository_impl.dart
  domain/
    entities/     {f}.dart
                  {sub}.dart                      (per sub-class)
    repositories/ {f}_repository.dart
    usecases/     get_{f}.dart
  presentation/
    providers/    {f}_providers.dart

test/features/{f}/
  data/     {f}_model_test.dart
            {f}_repository_impl_test.dart
  domain/   {f}_entity_test.dart
            get_{f}_usecase_test.dart
test/helpers/  {f}_fixture.dart

lib/core/
  network/  dio_provider.dart  auth_interceptor.dart  …
  models/   paginated_response.dart  paginated_state.dart  …
  widgets/  paginated_list_view.dart  …
```

---

## Options Cheatsheet

| Checkbox      | What it generates                                              |
| ------------- | -------------------------------------------------------------- |
| ✨ Freezed    | `@freezed` + `part '…freezed.dart'` in entity + model          |
| 🎯 Dartz      | `Either<Failure, T>` in repository + usecase                   |
| 🔄 Riverpod   | `StateNotifierProvider` in providers file                      |
| 🌐 Retrofit   | `@RestApi()` in remote data source                             |
| 💾 Hive       | `@HiveType()` + `HiveObject` in model; Hive local source       |
| 🧪 Unit Tests | 5 test files + fixture helper                                  |
| 📄 Pagination | `PaginatedResponse<T>` + state + mixin + widget in `lib/core/` |
| Requires Auth | Authenticated Dio provider reference in providers              |

---

## FAQ

**Q: I see `your_app` in test imports — how do I fix it?**  
A: Replace `your_app` with your actual Flutter package name from `pubspec.yaml`.

**Q: Can I edit a field after adding it?**  
A: Yes — double-click the row in the field table, or select it and click ✏️ Edit.

**Q: How do I handle a `List<Member>` field when `Member` is a sub-class?**  
A: Parse your schema (Dart or JSON) and the generator detects it. Or manually add a sub-class via ➕, then the type combo will offer `Member` and `List<Member>`.

**Q: Why does `build_runner` fail?**  
A: Run `flutter pub get` first, then `flutter pub run build_runner build --delete-conflicting-outputs`.

**Q: Can I save my configuration and reuse it?**  
A: Yes — use **Save Config** under the bottom bar. It saves all fields, options, and sub-classes to a `.json` file you can reload later.

**Q: The sub-classes panel shows "none detected" even after parsing.**  
A: The parser only creates sub-classes when a **second class** is detected in the input. A single-class Dart paste or JSON with no nested objects will only fill the main field table.
