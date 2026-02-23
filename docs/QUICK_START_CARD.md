# ⚡ Quick Start Card

> Flutter Clean Architecture Generator v3.0

---

## 1 — Install & Launch

```bash
pip install -r requirements.txt
python flutter_clean_arch_generator.py
```

Windows: double-click **`run_generator.bat`**  
Mac / Linux: `./run_generator.sh`

---

## 2 — Basic Setup tab `(Step 1 of 4)`

| Field                    | What to enter                                         |
| ------------------------ | ----------------------------------------------------- |
| **Flutter Project Path** | Root of your project (where `pubspec.yaml` lives)     |
| **Feature Name**         | `snake_case` — e.g. `user_profile`, `product_catalog` |

💡 Click **Auto-detect** to find `pubspec.yaml` automatically.  
💡 Or pick a **Quick Template** (Auth / Product / Blog / Order) to pre-fill fields.

---

## 3 — Entity & Fields tab `(Step 2 of 4)`

### Option A — Paste Dart code

1. Paste a Dart class (or multiple classes) into the right panel
2. Click **🔍 Parse Fields**
3. Primary class fields appear in the table; sub-classes appear in the panel below

### Option B — Paste JSON

1. Paste a raw JSON object `{ "id": 1, "name": "Alice", "role": { ... } }` into the right panel
2. Click **🔍 Parse Fields** — types are inferred automatically; nested objects become sub-classes

### Option C — Add manually

1. Pick a **Type** from the dropdown (includes sub-class types after parsing)
2. Enter a **Field Name**
3. Check **Nullable (?)** if needed
4. Click **➕ Add Field**

### Managing sub-classes

- **➕ Add Sub-Class** — opens a full editor dialog; optionally adds the class as a field
- **✏️ Edit Sub-Class** — select a sub-class row first, then click Edit
- **🗑️ Remove Sub-Class** — select a sub-class row first

---

## 4 — Options tab `(Step 3 of 4)`

Check what you need:

| Option                 | Enables                                       |
| ---------------------- | --------------------------------------------- |
| ✨ Freezed             | Immutable entities + models with `copyWith`   |
| 🎯 Dartz               | `Either<Failure, T>` return types             |
| 🔄 Riverpod            | StateNotifier + providers                     |
| 🌐 Retrofit            | Type-safe API client annotations              |
| 💾 Hive                | Local cache data source                       |
| 🧪 Generate Unit Tests | 5 test files per feature                      |
| 📄 Pagination          | Offset or cursor-based paginated list support |
| ⚙️ Dio Config          | Dio + interceptors in `lib/core/network/`     |

The **File Structure Preview** text shows exactly which files will be created.

---

## 5 — Preview tab `(Step 4 of 4)`

- The **left tree** lists every `.dart` file that will be generated (feature, tests, core)
- Click any file node to see the generated source in the right pane
- Click **✨ Generate Files** to write everything to disk

---

## After Generation

```bash
flutter pub get
# if Freezed is enabled:
flutter pub run build_runner build --delete-conflicting-outputs
```

---

## Type Quick-Reference

| Dart type              | JSON / field example                  |
| ---------------------- | ------------------------------------- |
| `String`               | `"name": "Alice"`                     |
| `int`                  | `"age": 30`                           |
| `double`               | `"price": 9.99`                       |
| `bool`                 | `"isActive": true`                    |
| `DateTime`             | `"createdAt": "2024-01-01T00:00:00Z"` |
| `List<String>`         | `"tags": ["a", "b"]`                  |
| `List<Member>`         | `"members": [{ ... }]`                |
| `Map<String, dynamic>` | `"meta": { "key": "val" }`            |
| `CustomClass?`         | nullable sub-class                    |
